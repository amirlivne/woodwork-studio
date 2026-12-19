/**
 * Project-Agnostic Human-Readable Part Name Formatter & Lookup
 * Derives concise, explicit woodworking piece names purely from `project.parts[].name`
 * and `project.sheets[].placements[].name` — ZERO hardcoded cabinet code dictionaries!
 */

/**
 * Rule-based cleanup turning verbose CAD part descriptions into crisp, self-explanatory labels.
 * Examples:
 *   "Outer Side Panel (Left)" -> "Outer Side"
 *   "Drawer Left Side (Left Bottom (Blocks / Bulky))" -> "Bot Drawer Side"
 *   "Drawer Bottom 16 mm Inset (Left Bottom (Blocks / Bulky))" -> "Drawer Bottom"
 *   "Fixed Mid-Shelf (Zone Divider)" -> "Fixed Mid Shelf"
 *   "Fixed Upper-Top Shelf (Penthouse Floor)" -> "Fixed Top Shelf"
 *   "Top Wall-Anchoring Nailer" -> "Top Wall Nailer"
 *   "Plinth Side & Center Stretchers" -> "Plinth Stretcher"
 *   "Upper Kid Drawer Sub-Front/Back (250 mm)" -> "Upper Drawer End"
 */
export function shortPartLabel(rawName) {
  if (!rawName) return '';
  const orig = String(rawName).trim();

  // Extract optional tier qualifier from parentheticals before stripping them
  // (only if the main stem doesn't already specify Bottom/Top/Upper/Lower/Mid)
  const firstParenIdx = orig.indexOf('(');
  const stemRaw = firstParenIdx >= 0 ? orig.slice(0, firstParenIdx).trim() : orig;
  const parenRaw = firstParenIdx >= 0 ? orig.slice(firstParenIdx) : '';

  let tierPrefix = '';
  const isDrawerStem = /\bdrawer\b/i.test(stemRaw);
  const stemHasTier = /\b(bottom|bot|top|upper|lower|mid|middle|base|penthouse)\b/i.test(stemRaw);
  if (isDrawerStem && !stemHasTier && parenRaw) {
    if (/\bupper\b/i.test(parenRaw)) tierPrefix = 'Upper ';
    else if (/\bmiddle\b/i.test(parenRaw)) tierPrefix = 'Mid ';
    else if (/\btop\b/i.test(parenRaw)) tierPrefix = 'Top ';
    else if (/\bbottom\b/i.test(parenRaw)) tierPrefix = 'Bot ';
  }

  // Preserve a concise thin-sheet thickness tag like "(4 mm)" (<= 12 mm)
  // while still stripping verbose role/position/height parentheticals like "(Left — Sub-Front)" or "(280 mm)"
  let thinTag = '';
  const thinMatch = orig.match(/\(\s*(\d+(?:\.\d+)?)\s*mm(?:\s*[,;—–-][^()]*)?\)/i);
  if (thinMatch && Number(thinMatch[1]) > 0 && Number(thinMatch[1]) <= 12) {
    thinTag = ` (${thinMatch[1]} mm)`;
  }

  // Strip parentheticals (including nested ones)
  let s = orig;
  let prev = '';
  while (s !== prev) {
    prev = s;
    s = s.replace(/\([^()]*\)/g, ' ');
  }

  // Strip inline mm measurements & filler technical adjectives
  s = s
    .replace(/\b\d+(?:\.\d+)?\s*mm\b/gi, ' ')
    .replace(/\binset\b/gi, ' ')
    .replace(/\bsurface[- ]mounted\b/gi, ' ')
    .replace(/\bfull[- ]overlay\b/gi, ' ')
    .replace(/\bwall[- ]anchoring\b/gi, 'Wall')
    .replace(/\bupper[- ]top\b/gi, 'Top')
    .replace(/\bmid[- ]shelf\b/gi, 'Mid Shelf')
    .replace(/\bcenter vertical divider\b/gi, 'Center Divider')
    .replace(/\bsub[- ]front\s*\/\s*back\b/gi, 'End')
    .replace(/\bfront\s*&\s*back rails?\b/gi, 'Rail')
    .replace(/\bfront\s+toe[- ]kick\s+rail\b/gi, 'Front Rail')
    .replace(/\btoe[- ]kick\b/gi, '')
    .replace(/\bside\s*&\s*center stretchers?\b/gi, 'Stretcher')
    .replace(/\btop\s*&\s*bottom carcass panels?\b/gi, 'Top/Bot Carcass')
    .replace(/\bcarcass\s+(top|bottom)\s+panel\b/gi, 'Carcass $1')
    .replace(/\bouter side panels?\b/gi, 'Outer Side')
    .replace(/\bremovable upper shelves\b/gi, 'Removable Shelf')
    .replace(/\bupper adjustable shelves\b/gi, 'Adjustable Shelf')
    .replace(/\bupper kid\b/gi, 'Upper')
    .replace(/\bbottom drawer\b/gi, 'Bot Drawer')
    .replace(/\bdrawer (?:left|right) side\b/gi, 'Drawer Side')
    .replace(/\bdrawer back wall\b/gi, 'Drawer Back')
    .replace(/\b(?:left|right) side stretcher\b/gi, 'Stretcher')
    .replace(/\bcenter stretcher\b/gi, 'Stretcher')
    .replace(/\s+/g, ' ')
    .trim();

  // Singularize common plural noun endings so each piece/rectangle reads naturally
  const singularize = [
    [/\bShelves$/i, 'Shelf'],
    [/\bDoors$/i, 'Door'],
    [/\bFronts$/i, 'Front'],
    [/\bSides$/i, 'Side'],
    [/\bBottoms$/i, 'Bottom'],
    [/\bNailers$/i, 'Nailer'],
    [/\bRails$/i, 'Rail'],
    [/\bStretchers$/i, 'Stretcher'],
    [/\bPanels$/i, 'Panel'],
    [/\bDividers$/i, 'Divider'],
  ];
  for (const [re, rep] of singularize) {
    s = s.replace(re, rep);
  }

  if (tierPrefix && !new RegExp(`^${tierPrefix.trim()}\\b`, 'i').test(s)) {
    s = `${tierPrefix}${s}`;
  }

  // Final tidy-up
  s = s.replace(/\s+/g, ' ').trim();
  if (thinTag && s && !s.toLowerCase().includes(thinTag.trim().toLowerCase())) {
    s = `${s}${thinTag}`;
  }
  return s || orig;
}

/**
 * Strips instance suffixes like `-1`, `-2`, `-L`, `-R` to recover the base part code.
 */
export function basePartCode(codeOrLabel) {
  return String(codeOrLabel || '').replace(/-(?:\d+|[LR])$/i, '').trim();
}

/**
 * Builds a project-agnostic lookup `{ byId, byCode }` mapping every wooden part ID and code
 * to `{ fullName, shortName }`, reading both `project.sheets[].placements` and `project.parts`.
 */
export function buildPartLabelMap(project) {
  const byId = new Map();
  const byCode = new Map();

  // 1. Prefer sheet placement group names for code-level labels (they describe the generic group cleanly,
  //    e.g. "Bottom Drawer Sides (280 mm)" rather than a single left/right instance)
  for (const sheet of project?.sheets || []) {
    for (const pl of sheet.placements || []) {
      if (!pl.name) continue;
      const code = basePartCode(pl.code || pl.label);
      if (code && !byCode.has(code)) {
        byCode.set(code, {
          fullName: pl.name,
          shortName: shortPartLabel(pl.name),
        });
      }
    }
  }

  // 2. Index every wooden part by exact ID and backfill any missing base codes
  for (const part of project?.parts || []) {
    if (part.isHardware) continue;
    const entry = {
      fullName: part.name || part.code || part.id,
      shortName: shortPartLabel(part.name || part.code || part.id),
    };
    if (part.id) byId.set(part.id, entry);
    const code = basePartCode(part.code || part.id);
    if (code && !byCode.has(code)) {
      byCode.set(code, entry);
    }
  }

  return { byId, byCode };
}

/**
 * Resolves the explicit short label for a part or sheet placement.
 * Honors an explicit `shortLabel`/`shortName` field if provided in `project.json`,
 * otherwise derives cleanly from `name` / `labelMap`.
 */
export function resolvePartShortName(item, labelMap) {
  if (!item) return '';
  if (item.shortLabel) return String(item.shortLabel).trim();
  if (item.shortName) return String(item.shortName).trim();
  if (item.name) return shortPartLabel(item.name);
  if (labelMap) {
    if (item.id && labelMap.byId.has(item.id)) return labelMap.byId.get(item.id).shortName;
    const code = basePartCode(item.code || item.label);
    if (code && labelMap.byCode.has(code)) return labelMap.byCode.get(code).shortName;
  }
  return item.code || item.label || '';
}

/**
 * Annotates backticked or standalone known part codes inside a shop cut-step string
 * with their human-readable short name on first mention per step (e.g., `DS1` -> `DS1` (Bot Drawer Side)).
 */
export function annotateStepWithPartNames(stepText, labelMap) {
  if (!stepText || !labelMap?.byCode?.size) return String(stepText || '');
  const codes = Array.from(labelMap.byCode.keys()).sort((a, b) => b.length - a.length);
  if (!codes.length) return String(stepText);

  const escaped = codes.map((c) => c.replace(/[.*+?^${}()|[\]\\]/g, '\\$&'));
  const re = new RegExp(`(?<!\\w)(${escaped.join('|')})(?:-(?:\\d+|[LR]|\\d+\\.\\.\\d+|\\d+\\/\\d+))?(?!\\w)`, 'g');
  const seenInStep = new Set();

  return String(stepText).replace(re, (match, baseCode, offset, fullStr) => {
    if (seenInStep.has(baseCode)) return match;
    const info = labelMap.byCode.get(baseCode);
    if (!info?.shortName) return match;

    // Avoid duplicating if the explicit short name already appears right next to the code
    const windowBefore = fullStr.slice(Math.max(0, offset - 36), offset).toLowerCase();
    const windowAfter = fullStr.slice(offset + match.length, offset + match.length + 36).toLowerCase();
    const keyWord = info.shortName.toLowerCase().split(' ').pop();
    if (keyWord && keyWord.length > 3 && (windowBefore.includes(keyWord) || windowAfter.includes(keyWord))) {
      seenInStep.add(baseCode);
      return match;
    }

    seenInStep.add(baseCode);
    return `${match} (${info.shortName})`;
  });
}
