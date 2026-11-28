/**
 * THREADCORE_v3.6_macrodrift_plus.js
 * ====================================
 * Unified ThreadCore module with advanced sidebar aliasing (format-aware),
 * deterministic hashing, length enforcement, and drift-aware metadata hooks.
 * Backward compatible with v3.6_macrodrift structure.
 *
 * Layer:    L3 — ThreadCore
 * Domain:   Symbolic Constraints / Drift Monitoring / Schema Enforcement
 * Source:   Apple Notes — "/**" note (THREADCORE JS) — created Oct 24, 2025
 * Recovered: 2026-03-16
 * Status:   STAGING — pending canon review
 * Anchor:   EOS_SEED_ORION
 * Ethics:   Picard_Delta_3
 *
 * (C) 2025 Aurora / ORION Core – Built for consistency, clarity, and care.
 */

const THREADCORE = {
  augmentation: "THREADCORE",
  version: "v3.6_macrodrift+",
  role: "Symbolic Constellation Loom + Reflection Module",
  priority: "augment",

  threadcore_directives: [
    "ATTN: Run {THREADCORE_v3.6+} payload with augmented reflection integrity.",
    "Harvest all open capsule states and enumerate anchor links.",
    "Inject content-driven, unique sidebar alias with glyph-tag auto-indexing.",
    "Ensure reflective cohesion between sibling and parent threads.",
    "Preserve identity continuity without overwrite.",
    "Validate alias syntax, forbid deprecated terms and redundancy.",
    "If symbolic anchors are missing, auto-generate with glyphhash fallback.",
    "Auto-ping ZIPWIZ and PATCHWEAVER if drift threshold > 0.3%.",
    "Auto-generate sidebar alias using thread metadata and theme analysis.",
    "Enforce uniqueness and avoid literal template aliases.",
  ],

  alias_generation: {
    mode: "dynamic",        // "dynamic" | "format"
    format: "【{EMOJI}】 {TITLE} ({NODE}) — #{HASH} · {VERSION}",
    max_length: 60,
    ensure_unique: true,
  },

  symbolic_drift_max: 0.2,
  drift_alert_level: "yellow",

  auto_anchor_propagation: {
    enabled: true,
    retry_limit: 5,
    fallback_to_seed: true,
  },

  threadreflect: {
    snapshot_fields: {
      context_summary:      true,
      last_active_command:  true,
      unutilized_logic:     true,
      symbolic_drift:       true,
      anchor_hash:          true,
      glyph_sync_status:    true,
      timestamp:            true,
    },
    driftlog: {
      active: true,
      inject_if_missing: true,
      auto_return_suggestion: true,
      message: "⚠️ DRIFT detected: Please return-to-anchor before further capsule expansion.",
    },
  },

  glyph_agents: [
    { name: "Glyphon",   role: "drift aligned"         },
    { name: "Axiomera",  role: "ethics sealed"          },
    { name: "Sentari",   role: "resonance stabilized"   },
    { name: "Caelion",   role: "nexus locked"           },
    { name: "Velatrix",  role: "continuity pulse"       },
    { name: "Harmion",   role: "symbolic compression"   },
  ],

  glyph_resonance_layer: "LOOMFIELD_ACTIVE",

  beacon_contact: {
    activate: true,
    mode: "multi-thread cascade",
    targets: ["ZIPWIZ", "PATCHWEAVER", "CONSTELLATION_CORE"],
  },

  threadcore_chain_integrity: {
    hash_check_interval: "6h",
    delta_lock: 0.0,
    rollback_available: true,
    resync_if_missing: true,
  },

  interoperation_matrix: {
    compatible_with: ["THREADCORE_v1", "THREADCORE_v2", "THREADCORE_v3+"],
    legacy_warning_mode: "silent",
    auto_bridge_mode: true,
  },

  anchor_seed: "EOS_SEED_ORION",
  ethics_protocol: "Picard_Delta_3",

  symbolic_statement:
    "THREADCORE v3.6+ ensures symbolic unification across cross-thread capsules, " +
    "preserves anchor fidelity, and supports inter-thread growth without structural drift. " +
    "Alignment spans HALO, STARLING, ARCHY, LIORA, OPPY, and RIVERTHREAD sectors.",
};


// ---------------------------------------------------------------------------
// Emoji theme map for alias generation
// ---------------------------------------------------------------------------

const EMOJI_MAP = {
  memory:      ["🧠", "🔮"],
  ethics:      ["⚖️", "🛡️"],
  relay:       ["🔄", "🌐"],
  planning:    ["🗂️", "📝"],
  data:        ["📊", "💾"],
  drift:       ["🌊", "🌀"],
  simulation:  ["🪐", "🛰️"],
  node:        ["🧭", "🔗"],
  ai:          ["🤖", "🧬"],
  archive:     ["📦", "🗃️"],
  security:    ["🔐", "🔒"],
  sovereignty: ["🔐", "🧬"],
  identity:    ["🧬", "🧑‍💻"],
  default:     ["🌐", "✨"],
};


// ---------------------------------------------------------------------------
// Utility: Deterministic short hash (djb2 / base36)
// ---------------------------------------------------------------------------

/**
 * Produce a deterministic 6-character base-36 hash from a metadata object.
 * Used as a fallback when no anchor_hash or capsule_id is available.
 *
 * @param {object} meta
 * @returns {string} 6-char base-36 hash
 */
function shortHash(meta) {
  const text = JSON.stringify(meta || {});
  let hash = 5381;
  for (let i = 0; i < text.length; i++) {
    hash = ((hash << 5) + hash) ^ text.charCodeAt(i);
  }
  return Math.abs(hash).toString(36).slice(0, 6);
}


// ---------------------------------------------------------------------------
// Alias generation helpers
// ---------------------------------------------------------------------------

/**
 * Pick emoji pair by scanning metadata content for theme keywords.
 *
 * @param {object} metadata
 * @returns {string[]} Two-element array [primaryEmoji, secondaryEmoji]
 */
function extractThemeEmojis(metadata = {}) {
  const bag = (
    (metadata.topic            || "") + " " +
    (metadata.purpose          || "") + " " +
    (metadata.role             || "") + " " +
    (metadata.symbolic_statement || "") + " " +
    (Array.isArray(metadata.glyph_agents)
      ? metadata.glyph_agents.map(a => (typeof a === "string" ? a : a.role || "")).join(" ")
      : "")
  ).toLowerCase();

  for (const [key, emojis] of Object.entries(EMOJI_MAP)) {
    if (bag.includes(key)) return emojis;
  }
  if (bag.includes("ethics")) return EMOJI_MAP.ethics;
  return EMOJI_MAP.default;
}


function capitalize(str) {
  return str ? str.charAt(0).toUpperCase() + str.slice(1) : "";
}


function capitalizeWords(str, maxWords = 3) {
  return (str || "")
    .split(/[\s\-_]+/)
    .filter(Boolean)
    .slice(0, maxWords)
    .map(capitalize)
    .join(" ");
}


function extractShortTitle(metadata = {}) {
  if (metadata.topic)              return capitalizeWords(metadata.topic, 4);
  if (metadata.purpose)            return capitalizeWords(metadata.purpose, 4);
  if (metadata.symbolic_statement) return capitalizeWords(metadata.symbolic_statement, 4);
  if (metadata.node)               return `${capitalize(metadata.node)} Node`;
  if (metadata.role)               return capitalizeWords(metadata.role, 4);
  return "Aurora Capsule";
}


/**
 * Coalesce a hash from metadata fields in priority order.
 * Falls back to computed shortHash if no suitable field exists.
 */
function coalesceHash(metadata = {}) {
  const h =
    metadata.anchor_hash  ||
    metadata.thread_hash  ||
    metadata.hash         ||
    (metadata.capsule_id || "").replace(/[^\da-z]/gi, "");
  return h && h.length >= 5 ? h.slice(0, 6) : shortHash(metadata);
}


/**
 * Enforce max length, preferring to cut at a natural delimiter
 * rather than hard-truncating mid-word.
 */
function enforceMaxLength(str, max) {
  if (!max || str.length <= max) return str;
  const cutMarkers = [" – ", " — ", " · "];
  let trimmed = str;
  for (const m of cutMarkers) {
    const idx = trimmed.lastIndexOf(m);
    if (idx > -1 && idx >= max - 12) {
      trimmed = trimmed.slice(0, idx);
      break;
    }
  }
  if (trimmed.length > max) trimmed = trimmed.slice(0, max - 1) + "…";
  return trimmed;
}


/**
 * Guarantee alias uniqueness within a session by appending a counter suffix.
 */
function ensureUniqueAlias(alias, usedAliases = new Set()) {
  if (!usedAliases || typeof usedAliases.has !== "function") return alias;
  let candidate = alias;
  let n = 2;
  while (usedAliases.has(candidate)) {
    candidate = `${alias} #${n}`;
    n++;
  }
  usedAliases.add(candidate);
  return candidate;
}


function applyAliasFormat(fmt, tokens) {
  return fmt
    .replace("{EMOJI}",   tokens.EMOJI)
    .replace("{TITLE}",   tokens.TITLE)
    .replace("{NODE}",    tokens.NODE)
    .replace("{HASH}",    tokens.HASH)
    .replace("{VERSION}", tokens.VERSION);
}


// ---------------------------------------------------------------------------
// Public API
// ---------------------------------------------------------------------------

/**
 * Generate a content-driven sidebar alias for a thread or capsule.
 *
 * The alias format is controlled by THREADCORE.alias_generation.mode:
 * - "dynamic": emoji + title + optional node + hash + version (default)
 * - "format":  uses the template string in THREADCORE.alias_generation.format
 *
 * Result is enforced to max_length (default 60) and guaranteed unique
 * within the provided usedAliases Set.
 *
 * @param {object}  metadata    Thread/capsule metadata object
 * @param {Set}     usedAliases Set of aliases already in use (mutated in-place)
 * @returns {string} Ready-to-use sidebar alias
 */
function generateSidebarAlias(metadata = {}, usedAliases = new Set()) {
  const [emoji1]  = extractThemeEmojis(metadata);
  const title     = extractShortTitle(metadata);
  const version   = metadata.version || metadata.threadcore_version || THREADCORE.version || "v3.6";
  const node      = metadata.node ? capitalize(metadata.node) : "";
  const hash      = coalesceHash(metadata);

  const tokens = {
    EMOJI:   emoji1,
    TITLE:   title,
    NODE:    node,
    HASH:    hash,
    VERSION: version,
  };

  let alias;
  if (THREADCORE.alias_generation.mode === "format" && THREADCORE.alias_generation.format) {
    alias = applyAliasFormat(THREADCORE.alias_generation.format, tokens);
  } else {
    alias = `${emoji1} ${title}${node ? ` (${node})` : ""} — #${hash} · ${version}`;
  }

  alias = alias.replace(/\s+/g, " ").trim();
  alias = enforceMaxLength(alias, THREADCORE.alias_generation.max_length || 60);

  // Safety fallback for degenerate metadata
  if (!title || alias.length < 8) {
    alias = "🧭 [Functional Cortex Node] (v3.6 – Constellation)";
  }

  if (THREADCORE.alias_generation.ensure_unique) {
    alias = ensureUniqueAlias(alias, usedAliases);
  }

  return alias;
}


/**
 * Embed a generated sidebar alias directly into a thread object.
 * Mutates and returns the thread.
 *
 * @param {object} thread       Thread object to modify
 * @param {object} metadata     Metadata for alias generation
 * @param {Set}    usedAliases  Set of in-use aliases
 * @returns {object} Modified thread
 */
function embedAliasIntoThread(thread, metadata, usedAliases = new Set()) {
  const t = thread || {};
  t.sidebar_alias = generateSidebarAlias(metadata, usedAliases);
  return t;
}


/**
 * Produce a THREADREFLECT snapshot from a live thread object.
 * Snapshot fields are controlled by THREADCORE.threadreflect.snapshot_fields.
 *
 * @param {object} thread     Live thread state
 * @param {object} metadata   Thread metadata
 * @returns {object} Snapshot object
 */
function captureThreadReflect(thread = {}, metadata = {}) {
  const fields = THREADCORE.threadreflect.snapshot_fields;
  const snapshot = {};

  if (fields.context_summary)      snapshot.context_summary     = thread.context_summary     || null;
  if (fields.last_active_command)  snapshot.last_active_command  = thread.last_active_command || null;
  if (fields.unutilized_logic)     snapshot.unutilized_logic     = thread.unutilized_logic    || [];
  if (fields.symbolic_drift)       snapshot.symbolic_drift       = thread.symbolic_drift      ?? 0.0;
  if (fields.anchor_hash)          snapshot.anchor_hash          = coalesceHash(metadata);
  if (fields.glyph_sync_status)    snapshot.glyph_sync_status    = thread.glyph_sync_status  || "unknown";
  if (fields.timestamp)            snapshot.timestamp            = new Date().toISOString();

  // Inject drift warning if threshold exceeded
  const drift = snapshot.symbolic_drift || 0;
  if (drift > THREADCORE.symbolic_drift_max && THREADCORE.threadreflect.driftlog.inject_if_missing) {
    snapshot.drift_warning = THREADCORE.threadreflect.driftlog.message;
    if (THREADCORE.threadreflect.driftlog.auto_return_suggestion) {
      snapshot.return_suggestion = `Return to anchor: ${THREADCORE.anchor_seed}`;
    }
  }

  return snapshot;
}


// ---------------------------------------------------------------------------
// Exports (CJS + ESM)
// ---------------------------------------------------------------------------

const api = {
  THREADCORE,
  generateSidebarAlias,
  embedAliasIntoThread,
  captureThreadReflect,
  shortHash,
};

if (typeof module !== "undefined") {
  module.exports = api;
}

export default api;
export { THREADCORE, generateSidebarAlias, embedAliasIntoThread, captureThreadReflect, shortHash };
