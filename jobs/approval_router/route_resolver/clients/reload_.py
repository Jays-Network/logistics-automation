"""RELOAD -- ROUTE 'Reload-DRC-LOCAL' is resolved via the LOCAL ROUTE column."""

from ..shared import folder_match
from ..util import client_logger, norm

CLIENT_SLUG = "reload"
MAIN_SHEET_ID = 1307544392781700
INVOICING_FOLDER_ID = 2409098722469764
ROUTE_PREFIXES = ("reload",)

log = client_logger(CLIENT_SLUG)

# RELOAD's special case: when ROUTE == "Reload-DRC-LOCAL", the LOCAL ROUTE
# column (not ROUTE) determines the real target — one of 4 sheets. Confirmed
# live against the real LOCAL ROUTE picklist 2026-09-13 (29 options, matches
# Jay's original table exactly). Keyed by normalized LOCAL ROUTE value.
RELOAD_TRIGGER_ROUTE = "reload-drc-local"

RELOAD_KOLWEZI = 907292680605572
RELOAD_LIKASI = 3831881941340036
RELOAD_FUNGURUME = 4887378744266628
# Sheet renamed "Kasumbalesa" -> "Lubumbashi" by Jay, 2026-09-16 (manual
# Smartsheet UI change -- no API for renames). Same sheet_id, routing is
# ID-based so this needed no other code change. The "KAS" suffix in the
# LOCAL ROUTE picklist values below is unrelated -- that's the
# Kasumbalesa border-crossing abbreviation on the main-tracking side,
# confirmed staying as-is.
RELOAD_LUBUMBASHI = 869874388651908

RELOAD_LOCAL_ROUTE_MAP: dict[str, int] = {
    normalized: RELOAD_KOLWEZI for normalized in (
        "reload-deziwa - kas", "reload-metalkol - kas", "reload-comilu - kas",
        "reload-hmc - kas", "reload-tcc - kas", "reload-brother - kas",
        "reload-kamoa - kas", "reload-kamoa - sak", "reload-lcs - kas",
        "reload-mmt - kas", "reload-zfm - kas", "reload-mkm - kas",
        "reload-kas - kamoa", "reload-kms - kas", "reload-kcc - kas",
        # Added 2026-10-15 (per Jay). Note: no space before hyphen in the
        # live picklist value "RELOAD-SICO- KAS".
        "reload-sico- kas",
        # Added 2026-10-16 (per Jay): MUMI is Kolwezi.
        "reload-mumi - kas", "reload-mumi - sak",
        # Added 2026-11-24 (per Jay): MUSONOI is in the Kolwezi area. LOCAL ROUTE
        # picklist options did not exist yet -- exact spelling unconfirmed, so
        # plausible hyphen/space variants are listed (matching is already
        # case/extra-space tolerant).
        "reload-musonoi-kas", "reload-musonoi - kas", "reload-musonoi- kas",
        "reload-musonoi-sak", "reload-musonoi - sak", "reload-musonoi- sak",
        # Added 2026-12-14 (per Jay): MKM - SAKANIA, same destination as the
        # existing MKM - KAS route. Picklist spelling unconfirmed ("SAKANIA" vs the
        # older "SAK"), so both spellings and the usual hyphen/space variants listed.
        "reload-mkm - sakania", "reload-mkm-sakania", "reload-mkm- sakania", "reload-mkm - sak", "reload-mkm-sak", "reload-mkm- sak",
        # Added 2026-12-14 (per Jay): METALKOL - SAKANIA, same destination as the
        # existing METALKOL - KAS route. Picklist spelling unconfirmed ("SAKANIA" vs the
        # older "SAK"), so both spellings and the usual hyphen/space variants listed.
        "reload-metalkol - sakania", "reload-metalkol-sakania", "reload-metalkol- sakania", "reload-metalkol - sak", "reload-metalkol-sak", "reload-metalkol- sak",
        # Added 2026-12-14 (per Jay): ZFM - SAKANIA, same destination as the
        # existing ZFM - KAS route. Picklist spelling unconfirmed ("SAKANIA" vs the
        # older "SAK"), so both spellings and the usual hyphen/space variants listed.
        "reload-zfm - sakania", "reload-zfm-sakania", "reload-zfm- sakania", "reload-zfm - sak", "reload-zfm-sak", "reload-zfm- sak",
    )
}
RELOAD_LOCAL_ROUTE_MAP.update({
    normalized: RELOAD_LIKASI for normalized in (
        "reload-ruba - mokambo", "reload-ruba mine - kas", "reload-smco - kas",
        "reload-kambove - kas", "reload-kpm - kas",
        # Added 2026-10-15 (per Jay).
        "reload-jcm - kas", "reload-excellent-kas", "reload-mjm-kas",
    )
})
RELOAD_LOCAL_ROUTE_MAP.update({
    normalized: RELOAD_FUNGURUME for normalized in (
        "reload-tfm - mokambo", "reload-tfm - kas", "reload-tfm - sak",
        "reload-lamikal - kas", "reload-lamikal - sak", "reload-kfm - mokambo",
        "reload-kisenda - kas",
        # Added 2026-10-16 (per Jay): KFM is Fungurume.
        "reload-kfm - kas",
        # Added 2026-11-24 (per Jay): JOVI MINE is in the same area as KFM
        # (Kisanfu) = Fungurume. Spelling variants as above.
        "reload-jovi mine - kas", "reload-jovi mine-kas", "reload-jovi mine- kas",
        "reload-jovi mine - sak", "reload-jovi mine-sak", "reload-jovi mine- sak",
        # Added 2026-12-14 (per Jay): KFM - SAKANIA, same destination as the
        # existing KFM - KAS route. Picklist spelling unconfirmed ("SAKANIA" vs the
        # older "SAK"), so both spellings and the usual hyphen/space variants listed.
        "reload-kfm - sakania", "reload-kfm-sakania", "reload-kfm- sakania", "reload-kfm - sak", "reload-kfm-sak", "reload-kfm- sak",
        # Added 2026-11-12 (per Jay): HCM - KAS is Fungurume (first added
        # 2026-11-11 as Kolwezi by mistake). Not to be confused with HMC - KAS,
        # which is Kolwezi. Spelling variants listed (matching is already
        # case/extra-space tolerant).
        "reload-hcm - kas", "reload-hcm-kas", "reload-hcm- kas",
    )
})
RELOAD_LOCAL_ROUTE_MAP.update({
    normalized: RELOAD_LUBUMBASHI for normalized in (
        "reload-sem - kas", "reload-kicc - kas",
        # Added 2026-10-15 (per Jay).
        "reload-stl - kas",
        # Added 2026-10-15 (per Jay): "Kasumbalesa" = the Lubumbashi sheet.
        # Note the live picklist spelling is "KINSENDA-JAS" (not KISENDA/KAS).
        "reload-kinsenda-jas",
        # Added 2026-10-28 (per Jay): SURYA is Lubumbashi. The LOCAL ROUTE
        # picklist option did not exist yet when this was added, so the exact
        # live spelling is unconfirmed -- the plausible hyphen/space variants
        # are all listed (matching is already case/extra-space tolerant).
        "reload-surya - kas", "reload-surya-kas", "reload-surya- kas",
    )
})


def _resolve_local_route(local_route_value):
    """Returns (sheet_id_or_None, reason) -- same contract as resolve_target_sheet_id()."""
    if not local_route_value or not local_route_value.strip():
        return None, "RELOAD-DRC-LOCAL but LOCAL ROUTE column is blank"
    normalized_local = norm(local_route_value)
    sheet_id = RELOAD_LOCAL_ROUTE_MAP.get(normalized_local)
    if sheet_id is None:
        return None, f"RELOAD LOCAL ROUTE value not in known map: {local_route_value!r}"
    return sheet_id, "RELOAD local route map"


def process_row(conn, ss_client, main_sheet_id, row, columns_by_id, stats, **ctx) -> bool:
    """No custom per-row flow for this client."""
    return False


SELFTEST_CASES = [("Reload-DRC-LOCAL", local, None, sheet_id) for local, sheet_id in RELOAD_LOCAL_ROUTE_MAP.items()] + [
    ("Reload-DRC-DAR", None, None, 1618272775524228),
    ("Reload-RGT-WVB", None, None, 5245664714772356),
    ("Reload-DRC-Ndola", None, None, 4187882989244292),
]


def resolve(route_value, local_route_value, commodity_value, folder_cache):
    """Returns (sheet_id_or_None, reason)."""
    # 1. ROUTE 'Reload-DRC-LOCAL' is resolved by the LOCAL ROUTE column (map above).
    if norm(route_value) == RELOAD_TRIGGER_ROUTE:
        return _resolve_local_route(local_route_value)
    # 2. Any other ROUTE: whole value must equal a sheet name in the folder.
    sheet_id, reason = folder_match.resolve_in_folder(
        CLIENT_SLUG, ROUTE_PREFIXES, INVOICING_FOLDER_ID, route_value, folder_cache)
    if sheet_id is None:
        log.debug("step 2 (folder match) failed: %s", reason)
    return sheet_id, reason
