/**
 * Which engine a watch runs. Accounts with engine access read `engine` (the line id, `standard` for the default) and
 * `engineRunning` (what runs it now: `engine` name and `release` id) on a watch; everyone else's watch has neither.
 * Neither field is in the public OpenAPI description, so the generated `Watch` type does not list them.
 */
export type EngineInfo = {
	/** The engine line the watch is on: `preview-211`, `standard`. */
	line: string | null;
	/** What names the engine that judges it now: a line id, `standard` or `other`. */
	running: string | null;
	/** The engine release that runs it, for example `v2-0.12.0`: the value to record for a benchmark. */
	release: string | null;
};

/** Optional extras of `watches.create` that are not in the public API description. */
export type CreateWatchOptions = {
	/**
	 * Optional: select the engine line the watch runs, for example `"preview-211"`, or `"standard"` for the default engine.
	 * Available to accounts with engine access; anyone else gets 400 `invalid_request` (`field: "engine"`).
	 * The line's release is stored on the watch, so it keeps that engine for its life.
	 */
	engine?: string;
};

type Loose = { engine?: unknown; engineRunning?: { engine?: unknown; release?: unknown } | null } | null | undefined;
const str = (v: unknown) => (typeof v === "string" ? v : null);

/** The engine of a watch returned by `watches.create/get/list/update`; `null` when the API sent no engine fields. */
export function engineOf(watch: unknown): EngineInfo | null {
	const w = watch as Loose;
	const line = str(w?.engine);
	const r = w?.engineRunning;
	if (line === null && !r) return null;
	return { line, running: str(r?.engine), release: str(r?.release) };
}
