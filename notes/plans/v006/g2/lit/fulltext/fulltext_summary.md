# Przesiew pełnego tekstu — zestawienie (2026-11-26)

Źródło: `batch_0..9.json` (agenci, pełny tekst przez pdftotext; instrukcja `agent_prompt.md`). Cytaty sprawdzone
automatycznie (`verify_quotes.py`): 267/276 dosłownie, 9 różni się tylko typografią, 1 parafraza poprawiona (M45).
Bez M55, M78, M81, S018 (podmienione PDF-y → brak dostępu). Bez twierdzeń `target_instance` (1: M65 na JAHS).
Stan pary = odczyt agenta [do kontroli próbki]; źródło wtórne względem kodowania autorów (krok 5).

Włączone: 96; wykluczone: 15.

| Para | Twierdzeń | Stany | Prace |
|---|---|---|---|
| batch size × learning rate | 60 | dependent 39, dependent_nonlinear 15, independent 4, unclear 2 | M01, M02, M03, M04, M05, M06, M07, M08, M09, M10, M12, M15, M16, M17, M19, M20, M22, M32, M34, M36, M47, M48, M49, M50, M53, M56, M83, S001, S002, S003, S005, S011, S013, S014, S020, S022, S023, S025, S055, S069, S070, S093, S094 |
| learning rate × weight decay | 26 | dependent 24, independent 1, unclear 1 | M22, M23, M24, M25, M26, M27, M28, M30, M31, M32, M33, M34, M35, M48, M52, M59, S044, S069, S095 |
| learning rate × network width | 23 | dependent 16, independent 5, dependent_nonlinear 1, unclear 1 | M07, M22, M27, M32, M35, M43, M50, M51, M52, M53, M54, M59, M60, M66, S002, S088, S092, S093 |
| batch size × lr schedule | 17 | dependent 13, dependent_nonlinear 3, unclear 1 | M02, M07, M08, M10, M15, M20, M56, S005, S009, S011, S015, S021, S023, S042 |
| lr schedule × optimizer choice | 13 | dependent 10, unclear 2, dependent_nonlinear 1 | M11, M44, M45, M72, S042, S101, S108 |
| lr schedule × weight decay | 12 | dependent 9, independent 1, dependent_nonlinear 1, unclear 1 | M23, M31, M34, M38, M48, S028, S044, S049, S054, S055, S095 |
| batch size × weight decay | 10 | dependent 8, independent 2 | M15, M16, M22, M23, M28, M35, M36, M53, M56, M59 |
| learning rate × momentum | 9 | dependent 8, unclear 1 | M02, M07, M08, M31, M48, M49, M65, M66, S050 |
| batch size × optimizer choice | 9 | dependent 5, dependent_nonlinear 2, independent 1, unclear 1 | M08, M12, M14, M15, M16, S009, S022, S069 |
| optimizer choice × weight decay | 8 | dependent 8 | M23, M24, M28, M30, M46, S054, S095, S178 |
| learning rate × lr schedule | 8 | dependent 7, independent 1 | M34, M62, S002, S003, S042, S050, S095, S107 |
| batch size × momentum | 7 | dependent 4, dependent_nonlinear 2, independent 1 | M02, M08, M14, M16, M49, M56, S013 |
| learning rate × optimizer choice | 5 | dependent 4, dependent_nonlinear 1 | M04, M07, M43, M46, M47 |
| batch size × network width | 4 | dependent_nonlinear 2, dependent 1, independent 1 | M27, M56, M82 |
| data augmentation × weight decay | 4 | dependent 2, unclear 1, independent 1 | M33, M39, M40, S083 |
| learning rate × width | 4 | dependent 4 | M61, S086 |
| network width × weight decay | 3 | dependent 2, independent 1 | M35, M50, M52 |
| data augmentation × dropout | 3 | dependent 3 | M39, M40, S067 |
| lr schedule × momentum | 3 | dependent 2, independent 1 | M48, S021, S055 |
| network width × optimizer choice | 3 | dependent 3 | M54, M67, S092 |
| weight decay × width | 3 | dependent 3 | M61, S178 |
| learning rate schedule × weight decay | 2 | dependent 2 | M26, M37 |
| dropout × weight decay | 2 | unclear 1, dependent 1 | M39, S083 |
| momentum × network width | 2 | independent 2 | M50, M66 |
| data augmentation × learning rate | 2 | dependent 2 | M66, S073 |
| data augmentation × lr schedule | 2 | dependent 2 | S073, S095 |
| batch size × dropout | 1 | unclear 1 | M09 |
| learning rate schedule × momentum | 1 | dependent 1 | M37 |
| momentum × optimizer choice | 1 | dependent 1 | M46 |
| dropout × network width | 1 | unclear 1 | M50 |
| lr schedule × network width | 1 | independent 1 | M50 |
| batch size × learning rate schedule | 1 | dependent 1 | M83 |
| batch size × data augmentation | 1 | dependent 1 | S070 |
| data augmentation × network width | 1 | independent 1 | S076 |

**Luki (brak twierdzeń):** operacje komórki × operacje (P1), funkcja aktywacji; f2 tylko 11 twierdzeń.

**Wykluczone:** M29 (method_only), M63 (no_pair), M64 (claim_without_evidence), M68 (other), M70 (no_pair), M73 (no_pair), M74 (claim_without_evidence), M76 (method_only), M79 (claim_without_evidence), M80 (no_pair), S043 (claim_without_evidence), S045 (other), S056 (claim_without_evidence), S130 (other), S152 (claim_without_evidence)
