import { copyFile, mkdir, open } from "node:fs/promises";
import { resolve } from "node:path";
import { crc32 } from "node:zlib";

const source = new URL("./entry.png", import.meta.url);
const outputDirectory = process.env.MAKEFUN_OUTPUT_DIR || "/output";
const pngSignature = Buffer.from([137, 80, 78, 71, 13, 10, 26, 10]);
const ihdrType = Buffer.from("IHDR");
const pngBitDepths = new Map([
  [0, [1, 2, 4, 8, 16]],
  [2, [8, 16]],
  [3, [1, 2, 4, 8]],
  [4, [8, 16]],
  [6, [8, 16]],
]);
const maxBytes = 1_048_576;
const maxSide = 1024;

async function readPngHeader() {
  const file = await open(source, "r");
  try {
    const header = Buffer.alloc(33);
    const { bytesRead } = await file.read(header, 0, header.length, 0);
    if (
      bytesRead !== header.length ||
      !header.subarray(0, 8).equals(pngSignature) ||
      header.readUInt32BE(8) !== 13 ||
      !header.subarray(12, 16).equals(ihdrType) ||
      crc32(header.subarray(12, 29)) !== header.readUInt32BE(29)
    ) {
      throw new Error("entry.png has an invalid PNG header");
    }

    const width = header.readUInt32BE(16);
    const height = header.readUInt32BE(20);
    if (width === 0 || height === 0 || width > 0x7fffffff || height > 0x7fffffff) {
      throw new Error("entry.png has invalid PNG dimensions");
    }
    const bitDepth = header[24];
    const colorType = header[25];
    if (
      !pngBitDepths.get(colorType)?.includes(bitDepth) ||
      header[26] !== 0 ||
      header[27] !== 0 ||
      header[28] > 1
    ) {
      throw new Error("entry.png has invalid PNG encoding fields");
    }

    const { size } = await file.stat();
    return { size, width, height };
  } finally {
    await file.close();
  }
}

try {
  const { size, width, height } = await readPngHeader();
  if (size > maxBytes || width > maxSide || height > maxSide) {
    console.error(
      `Warning: entry.png is ${size} bytes and ${width}×${height} px. Limits are ${maxBytes} bytes and ${maxSide}×${maxSide} px.`,
    );
  }
  await mkdir(outputDirectory, { recursive: true });
  await copyFile(source, resolve(outputDirectory, "entry.png"));
} catch (error) {
  console.error(error instanceof Error ? error.message : String(error));
  process.exitCode = 1;
}
