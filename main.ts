// Entry program for the "Sum up 28 November's world news in one image" bounty.
//
// The image (entry.png, drawn by draw.py and committed beside this file) is
// copied byte for byte to the output directory: /output in the grader, or
// $MAKEFUN_OUTPUT_DIR when set (local runs). A small self-check reads the PNG
// header and warns on stderr if the file would break the gate limits
// (at most 1 MiB, at most 1024x1024). No network, standard library only.

import { copyFileSync, mkdirSync, readFileSync, statSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const MAX_BYTES = 1048576; // 1 MiB
const MAX_SIDE = 1024;

const here = dirname(fileURLToPath(import.meta.url));
const source = join(here, "entry.png");
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
const target = join(outDir, "entry.png");

function warn(message: string): void {
  process.stderr.write(`warning: ${message}\n`);
}

// CRC-32 (IEEE) table, built once; used to verify every PNG chunk.
const CRC_TABLE = (() => {
  const table = new Uint32Array(256);
  for (let n = 0; n < 256; n++) {
    let c = n;
    for (let k = 0; k < 8; k++) {
      c = c & 1 ? 0xedb88320 ^ (c >>> 1) : c >>> 1;
    }
    table[n] = c >>> 0;
  }
  return table;
})();

function crc32(buf: Buffer, start: number, end: number): number {
  let crc = 0xffffffff;
  for (let i = start; i < end; i++) {
    crc = CRC_TABLE[(crc ^ buf[i]) & 0xff] ^ (crc >>> 8);
  }
  return (crc ^ 0xffffffff) >>> 0;
}

// Walk the chunk list: each chunk is length(4) + type(4) + data + crc(4).
// Returns true when every chunk's CRC matches and an IEND chunk ends the file.
function verifyChunks(bytes: Buffer): boolean {
  let offset = 8; // skip the 8-byte signature
  let sawIend = false;
  while (offset + 8 <= bytes.length) {
    const length = bytes.readUInt32BE(offset);
    const type = bytes.toString("ascii", offset + 4, offset + 8);
    const dataStart = offset + 8;
    const dataEnd = dataStart + length;
    if (dataEnd + 4 > bytes.length) {
      warn(`chunk ${type} at ${offset} runs past the end of the file`);
      return false;
    }
    const stored = bytes.readUInt32BE(dataEnd);
    const computed = crc32(bytes, offset + 4, dataEnd);
    if (stored !== computed) {
      warn(`chunk ${type} at ${offset} has a bad CRC`);
      return false;
    }
    offset = dataEnd + 4;
    if (type === "IEND") {
      sawIend = true;
      break;
    }
  }
  if (!sawIend) {
    warn("no IEND chunk found; the PNG looks truncated");
    return false;
  }
  return true;
}

function checkPng(path: string): void {
  const bytes = readFileSync(path);
  if (bytes.length > MAX_BYTES) {
    warn(`entry.png is ${bytes.length} bytes, over the ${MAX_BYTES}-byte gate limit`);
  }
  const signature = [0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a];
  const isPng = signature.every((b, i) => bytes[i] === b);
  if (!isPng) {
    warn("entry.png does not start with the PNG signature");
    return;
  }
  // IHDR is the first chunk: 8-byte signature, 4-byte length, "IHDR",
  // then width and height as big-endian uint32 at offsets 16 and 20.
  const width = bytes.readUInt32BE(16);
  const height = bytes.readUInt32BE(20);
  if (width > MAX_SIDE || height > MAX_SIDE) {
    warn(`entry.png is ${width}x${height}, over the ${MAX_SIDE}x${MAX_SIDE} gate limit`);
  }
  verifyChunks(bytes);
}

checkPng(source);
mkdirSync(outDir, { recursive: true });
copyFileSync(source, target);

const size = statSync(target).size;
process.stdout.write(`wrote ${target} (${size} bytes)\n`);
