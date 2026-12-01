import { mkdir, readFile, rename, rm, writeFile } from "node:fs/promises";
import { homedir } from "node:os";
import path from "node:path";
import { randomUUID } from "node:crypto";

const roles = new Set([
  "feature", "refactoring", "bug-fix", "perf-issue", "hillclimb", "judgment",
  "swarm-workers", "arena-runners", "arena-cross-judges", "interrogate-reviewers",
]);
const panels = new Set(["arena-runners", "arena-cross-judges", "interrogate-reviewers"]);
const root = path.join(process.env.CODEX_HOME || path.join(homedir(), ".codex"), "pstack", "models");
const [command, role, value, ...extra] = process.argv.slice(2);

function validate(seats) {
  if (!Array.isArray(seats) || !seats.length || (!panels.has(role) && seats.length !== 1))
    throw new Error("Use a nonempty array. Single-worker roles take exactly one seat.");
  for (const seat of seats) {
    if (seat === "inherit") continue;
    if (typeof seat !== "object" || seat === null || Array.isArray(seat) ||
        Object.keys(seat).some(key => !["model", "effort"].includes(key)) ||
        typeof seat.model !== "string" || !seat.model.trim() ||
        ("effort" in seat && (typeof seat.effort !== "string" || !seat.effort.trim())))
      throw new Error('Each seat is "inherit" or {"model":"…","effort":"…"} with optional effort.');
  }
  return seats;
}

async function main() {
  if (command === "roles" && role === undefined) return [...roles];
  if (!roles.has(role) || extra.length || !["get", "set"].includes(command) ||
      (command === "get" ? value !== undefined : value === undefined))
    throw new Error("Usage: models.mjs roles | get ROLE | set ROLE JSON_ARRAY");
  const file = path.join(root, role + ".json");
  if (command === "get") {
    try { return { role, source: "configured", seats: validate(JSON.parse(await readFile(file, "utf8"))) }; }
    catch (error) {
      if (error.code !== "ENOENT") throw error;
      const seats = role === "arena-cross-judges" ? [] :
        ["arena-runners", "interrogate-reviewers"].includes(role) ? ["inherit", "inherit"] : ["inherit"];
      return { role, source: "default", seats };
    }
  }
  const seats = validate(JSON.parse(value));
  await mkdir(root, { recursive: true, mode: 0o700 });
  const temporary = path.join(root, randomUUID() + ".tmp");
  try {
    await writeFile(temporary, JSON.stringify(seats) + "\n", { mode: 0o600, flag: "wx" });
    await rename(temporary, file);
  } finally {
    await rm(temporary, { force: true });
  }
  return { role, source: "configured", seats };
}

try { console.log(JSON.stringify(await main())); }
catch (error) { console.error(error.message); process.exitCode = 1; }
