# Pokrycie własności — sesja 3 (G4b)

Interfejs: `notes/plans/v006/g3/v006-interfaces.md` §11 (wersja 2, 2026-11-26) z §11.4 „Runda G4-1”; odpowiedzi `notes/plans/v006/g4/v006-g4-answers.md`. **Runda 2 (2026-11-27):** markery `needs_clarification` zdjęte; adnotacje (Qx) = odpowiedź, na której opiera się test. Pliki:
`NB` = `implementation/lib/tests/v006/level1/test_nb201_source.py`,
`AST` = `implementation/lib/tests/v006/level1/test_v005_ast_frozen.py`,
`PIPE` = `implementation/experiments/tests/v006/test_v006_pipeline.py`.


| ID | źródło | test(y) |
|---|---|---|
| W-B1 | G1-O6, rejestr „Wykluczone wszędzie”; I-B1 | NB `test_W_B1_W_B3_constants`, `test_W_B1_excluded_dataset_raises_before_any_data_access`, `test_W_B1_energy_functions_refuse_excluded_datasets` (Q3-03 a), `test_W_B1_instance_name`, `test_W_B1_default_api_is_nats_create_tss` (Q3-01 b) |
| W-B2 | G1-O6; `api_topology.py:311-317` (wg §11) | NB `test_W_B2_f1_is_100_minus_xvalid_accuracy_at_200_epochs`, `test_W_B2_missing_xvalid_raises_never_default` |
| W-B3 | G1-O6, G1-V6 (v), G2-D12 D1 | NB `test_W_B1_W_B3_constants`, `test_W_B3_seed_selects_that_trial`, `test_W_B3_seed_none_is_mean_over_seeds`, `test_W_B3_seed_outside_list_raises` |
| W-B4 | G1-O6; Li i in. 2021 §3.1 (s. 4) | NB `test_W_B4_f2_is_energy_of_same_dataset`, `test_W_B4_table_metadata_dataset_mismatch_raises`, `test_W_B4_default_table_is_energy_table_path_never_v005`, `test_W_B4_energy_table_path_is_per_dataset` (Q3-02 a) |
| W-B5 | v005 BM-2; §11.4 I-B2, I-B3 | NB `test_W_B5_nats_index_is_mandatory` (Q3-05); `nb201_data`: `test_W_B5_pickle_sha256_equals_v005`, `test_W_B5_table_has_15625_entries_and_source_metadata` (Q3-04 b, Q3-06: `input_resolution` = None), `test_W_B5_zero_index_mismatches_with_nats` (Q3-05, Q3-14), `test_W_B5_mismatch_counter_counts` |
| W-B6 | `substrates/nas_bench_201.py:117-125` (wg §11) | NB `test_W_B6_repeated_query_identical`, `test_W_B6_never_is_random_true_and_no_global_rng` |
| W-B7 | G1-T6 | NB `test_W_B7_never_queries_target_instance`, pośrednio `test_W_B1_excluded_dataset_raises_before_any_data_access`, `test_W_B4_default_table_is_energy_table_path_never_v005` |
| W-C1 | §3, §8, I-S10; §11.4 I-C1; §11.6 I-C1 (zmiana), I-C3 | PIPE `test_W_C1_config_equals_arm_config_and_graph_hash` (V0, KG, KG-random, weak, bad), `test_W_C1_graph_arms_differ_from_v0_hash`, `test_W_C1_seed_passed_through`, `test_W_C1_shadow_objective_required_when_shadow_on` (I2-12, I2-13; Q3-12, Q3-16) |
| W-C2 | G1-T6, D-G10, Q1-32; §11.6 I-B6 | PIPE `test_W_C2_strengths_file_from_other_fold_or_target_refused`, `test_W_C2_tampered_strengths_refused`, `test_W_C2_correct_strengths_file_accepted` (Q3-15), `test_W_C2_graph_arm_without_strengths_file_refused` (Q3-11 a) |
| W-C3 | G2-D1 (i)–(ii) | PIPE `test_W_C3_mo_ls_config_is_v005_unchanged`; seedy i przestrzenie MO-LS także w `test_W_C6_arm_by_space_matrix` |
| W-C4 | karta grafu §2, G1-10, G1-T4, G1-T6; §11.4 I-C2 | PIPE `test_W_C4_ten_target_instances`, `test_W_C4_no_source_instance_in_plan`, `test_W_C4_stage_spaces_within_plan` (Q3-09: pole `instance`) |
| W-C5 | G1-V3, G1-V11; §11.4 I-C2 | PIPE `test_W_C5_budget_350_only`, `test_W_C5_test_seeds_122_181`, `test_W_C5_determinism_check_on_dev_seed` (Q3-10 a) |
| W-C6 | karta grafu §2, Q1-22, G2-D1 | PIPE `test_W_C6_arm_by_space_matrix`, `test_W_C6_main_runs_4620` (Q3-09: `params.arm`), `test_W_C6_all_referenced_configs_exist` |
| W-C7 | v005-verification-protocol §5 | PIPE `test_W_C7_plan_keys_as_v005`, `test_W_C7_first_stage_is_checks_with_determinism`, `test_W_C7_checks_suite_contains_v006_level1_and_ast_test` |
| W-C8 | R2-D17 (a) | AST `test_W_C8_v005_ast_equals_frozen_commit`, kontrole komparatora: `test_W_C8_comparator_ignores_docstrings_only`, `test_W_C8_comparator_detects_behaviour_change`, `test_W_C8_detects_missing_and_extra_modules` |

Liczba testów (po parametryzacji, `--collect-only`): runda 1 — NB 70, AST 4, PIPE 21; runda 2 — NB 73, AST 4, PIPE 22; **runda 3 — NB 73, AST 4, PIPE 30**.

Kontrola testów (2026-11-26, poza repo, w scratchpadzie sesji): testy NB na atrapach uruchomione na roboczej
implementacji wzorcowej (63 passed, 7 skipped = W-B5 bez danych) i na 9 mutantach (brak sprawdzenia zbioru, seeda,
metadanych; sufiks `-valid`; domyślne `is_random`; `hp="12"`; `test-accuracy` zamiast `valid-accuracy`; wartość
domyślna przy braku `x-valid`; tablica v005) — każdy mutant łapany przez ≥ 2 testy. Logika W-C6 sprawdzona na
syntetycznym planie (poprawny przechodzi; 9-ramienne ramię na II-Plus i brak seeda — łapane). Implementacja
wzorcowa nie trafiła do repozytorium.

Kontrola rundy 2 (2026-11-27, scratchpad, usunięta): wzorzec z `api=` i nową sygnaturą `build_source_energy_table` — 66 passed, 7 skipped (W-B5 bez danych); mutanty: adapter ignorujący `api` (22 testy padają), `fast_mode=False` (2), domyślne `is_random` (19).

## Runda 4 (2026-11-27) — G4c, `HARN` = `implementation/experiments/tests/v006/test_v006_harness.py` (29 testów)

| ID | źródło | test(y) |
|---|---|---|
| W-H1 | W-C3, I-C1 | HARN `test_W_H1_v006_kinds_go_through_build_v006_method` (I-H2), `test_W_H1_other_kinds_identical_to_run_experiment` (MO-LS, RS) |
| W-H2 | §8, I-L2, I1-11 | HARN `test_W_H2_run_file_has_v006_key_with_section8_fields`, `test_W_H2_v006_key_equals_run_record`, `test_W_H2_iiplus_functional_duplicates_from_functional_key` (`iiplus_env`) |
| W-H3 | I-B6, Q3-11, G1-T6 | HARN `test_W_H3_base_strengths_path_naming`, `test_W_H3_graph_arm_bad_strengths_file_refused_before_first_evaluation`, `test_W_H3_graph_arm_reads_file_from_base_strengths_path`, `test_W_H3_v0_and_mo_ls_do_not_read_strengths_file` (I-H3) |
| W-H4 | W-G14, I-C3 | HARN `test_W_H4_shadow_outside_budget_and_counted`, `test_W_H4_shadow_answers_come_from_same_substrate`, `test_W_H4_shadow_actually_runs_on_separable_problem` (strażnik, Q3-25) |
| W-H5 | W-N9, W-B2 | HARN `test_W_H5_nb201_wrapper_is_single_fidelity_substrate`, `test_W_H5_iiplus_wrapper_single_fidelity_and_closed_by_pipeline` (I-H1), `test_W_H5_iiplus_one_bridge_per_process_closed_at_end` (`iiplus_env`) |
| W-H6 | R2-D17 (duch) | HARN `test_W_H6_search_space_v005_configs_unchanged`, `test_W_H6_substrate_v005_configs_delegate_to_run_experiment`, `test_W_H6_v006_substrate_registry` |
| W-H7 | W-C6, `run_pipeline.py:312-344`; §12.3 | HARN `test_W_H7_expanded_main_points_4620`, `test_W_H7_dry_run_computes_nothing`, `test_W_H7_manifest_hashes_cover_new_configs`, `test_W_H7_pipeline_v006_main_signature` |
| W-H8 | v005 checks; §12.3 I-H4 | HARN `test_W_H8_same_point_twice_identical_history_and_v006_key` (runda 5: test na wzorcach pól czasu usunięty) |
| W-H9 | I2-14 | HARN `test_W_H9_no_tracked_file_in_experiments_modified`, `test_W_H9_new_files_exist_and_untouched_registries` |

Stan 2026-11-27 (przed implementacją G4c): 2 przechodzą (W-H7: 4 620 punktów; W-H9: `git diff` pusty), reszta pada
na braku `scripts.run_experiment_v006`, `substrates.v006_substrates`, `scripts.run_pipeline_v006`.

Runda 5 (2026-11-27): HARN 29 testów (W-H8: −1, W-H7: +1); markerów brak. Stan: 3 przechodzą (W-H7 4 620, W-H7 hashe, W-H9 `git diff`), reszta pada na braku plików G4c.

## Runda 6 (2026-11-27) — HARN 33 testy (po parametryzacji)

| ID | źródło | test(y) |
|---|---|---|
| W-H1a | §12.4 I-H6, I2-17 | HARN `test_W_H1a_v006_loop_equals_run_single_for_mo_ls` (seedy 122, 7; Q3-26) |
| W-H2 (II-Plus) | §12.4 I-H5, I2-15 | HARN `test_W_H2_iiplus_functional_duplicates_from_functional_key` — `functional_key` na indeksach adaptera |
| W-H4 | §12.4 I-H7, I2-18 | HARN `test_W_H4_shadow_outside_budget_and_counted` (nierówność), `test_W_H4_shadow_answers_are_comparison_signs`, `test_W_H4_shadow_queries_hit_the_run_substrate`, `test_W_H4_shadow_actually_runs_on_coupled_problem`, `test_W_H4_substrate_queries_fully_accounted` (Q3-27) |
| W-H5 (II-Plus) | §12.4 I-H5 | HARN `test_W_H5_iiplus_wrapper_single_fidelity_and_closed_by_pipeline` — wartości domen na wejściu, indeksy u adaptera |

Wynik 2026-11-27 (`experiments/tests/v006`, środowisko II-Plus obecne): 62 przeszło, 1 padł (Q3-27).

Runda 7 (2026-11-27): W-H4 — `shadow_checks` (zdarzenia) i `shadow_evaluations` (zapytania cienia, §12.5); W-H1a i bilans
W-H4 bez markerów. `experiments/tests/v006`: 63 passed. Markerów `needs_clarification` w testach sesji 3: 0.

## Runda G4d (2026-11-28) — `G4D` = `implementation/experiments/tests/v006/test_v006_g4d.py` (59 testów)

| ID | źródło | test(y) |
|---|---|---|
| W-D2 | §13.1 I-D2; „Runda 10” I2-12 | G4D `test_W_D2_oracle_without_oracle_file_refused_before_first_evaluation`, `test_W_D2_oracle_bridge_without_file_refused`, `test_W_D2_oracle_bridge_refuses_plain_kg_strengths_file` (Q3-28) |
| W-D7 | §13.1 I-D7, R4 S22 | G4D `test_W_D7_kg_f1_f2_only_on_nb201_target_120_runs`; PIPE `test_W_C6_arm_by_space_matrix`, `test_W_C6_main_runs_4740` (zmienione); HARN `test_W_H7_expanded_main_points_4740` (zmienione) |
| W-D8 (potok) | §13.2 I-D8 | G4D `test_W_D8_selection_run_without_fold_refused_before_first_evaluation` (Q3-29), `test_W_D8_fold_path_naming` |
| W-D9 | §13.3 I-D9; A11, A11a | G4D `test_W_D9_stages_constant`, `test_W_D9_items_equal_a11a_table`, `test_W_D9_exact_a11a_item_accepted`, `test_W_D9_any_field_outside_a11a_refused`, `test_W_D9_item_outside_its_stage_refused`, `test_W_D9_fold_layout_refused`, `test_W_D9_ex6_all_rotations_accepted` (Q3-30) |
| W-D10 | §13.3 I-D10; A4 | G4D `test_W_D10_jahs_fcnet_measurement_before_g6a_refused`, `test_W_D10_nb201_sources_before_g6a_allowed` (Q3-31) |
| W-D11 | §13.3 I-D11; A11 EX1 / EX6, EX4, N-4 | G4D `test_W_D11_report_has_only_registry_fields` (Q3-32), `test_W_D11_ex4_only_with_b1`, `test_W_D11_ex4_b_class_must_be_recorded_before_run` (Q3-30); A10 bez testu (Q3-32) |
| W-D17 | §13.6 I-D20; A11a, N-4, N-5 | G4D `test_W_D17_selection_plan_ex1_7200`, `test_W_D17_selection_spaces_carry_fold` (Q3-29), `test_W_D17_pilots_plan_counts` (Q3-33), `test_W_D17_nhb2plus_baselines_plan`, `test_W_D17_n5_plan_committed_before_n4_and_hashed` (Q3-34) |
| W-D18 | §13.6 I-D21, R4 S20 | G4D `test_W_D18_run_root_named_by_item`, `test_W_D18_base_dir_read_only_after_g6b` (Q3-35) |
| W-D19 | §13.6 I-D22, R4 S23 | G4D `test_W_D19_s23_reads_only_cellcode_columns` (Q3-36) |

Zmienione w istniejących plikach: PIPE `ARMS` + KG-f1 / KG-f2, `test_W_C6_arm_by_space_matrix`, `test_W_C6_main_runs_4620`
→ `test_W_C6_main_runs_4740`; HARN `test_W_H7_expanded_main_points_4620` → `…_4740`.
Stan 2026-11-28 (przed implementacją G4d): `experiments/tests/v006` 61 przeszło, 61 padło; z G4D przechodzi 1
(`test_W_D2_oracle_bridge_without_file_refused`); reszta pada na braku `p3net.v006.stages`, planów G4d, KG-f1 / KG-f2
w `v006.yaml`, `fold` w `base_strengths_path`, skryptu S23 i poprawki I-D2.

## Runda G4d-2 (2026-11-28) — `G4D` 79 testów (po parametryzacji)

| ID | źródło | test(y) |
|---|---|---|
| W-D2 | I-D2; Q3-28 (odmowa symetryczna) | G4D `test_W_D2_oracle_without_oracle_file_refused_before_first_evaluation`, `test_W_D2_oracle_bridge_without_file_refused`, `test_W_D2_oracle_bridge_refuses_plain_kg_strengths_file`, `test_W_D2_graph_arms_refuse_oracle_file_in_bridge` (KG, KG-random, weak, bad), `test_W_D2_kg_refuses_oracle_file_before_first_evaluation`, `test_W_D2_kg_accepts_file_with_oracle_false` |
| W-D8 (potok) | I-D8; Q3-29, Q1-48 | G4D `test_W_D8_selection_run_without_fold_refused_before_first_evaluation`, `test_W_D8_fold_outside_ex1_refused`, `test_W_D8_selection_run_with_fold_reads_fold_file`, `test_W_D8_fold_path_naming` |
| W-D9 | I-D9; A11a po R5-A; Q3-30 | G4D `test_W_D9_stages_constant`, `test_W_D9_items_equal_a11a_table`, `test_W_D9_exact_a11a_item_accepted`, `test_W_D9_ex3_run_manifest_refused`, `test_W_D9_any_field_outside_a11a_refused`, `test_W_D9_item_outside_its_stage_refused`, `test_W_D9_fold_layout_refused`, `test_W_D9_ex6_all_rotations_accepted` |
| W-D10 | A4; Q3-31 | G4D `test_W_D10_jahs_fcnet_measurement_before_g6a_refused`, `test_W_D10_nb201_sources_before_g6a_allowed_target_never`, `test_W_D10_unknown_instance_refused` |
| W-D11 | I-D11; A10, EX4, N-4; Q3-30, Q3-32 | G4D `test_W_D11_report_has_only_registry_fields` (EX1, EX2 = A10, EX4, EX6, N-4), `test_W_D11_a10_report_zones_and_b_bar`, `test_W_D11_ex4_only_with_b1`, `test_W_D11_ex4_b_class_dates` |
| W-D17 | I-D20; A11a po R5-A; Q3-33, Q3-34 | G4D `test_W_D17_selection_plan_ex1_7200`, `test_W_D17_selection_spaces_carry_item_and_fold`, `test_W_D17_pilots_plan_counts` (EX2 150, EX4 150, EX5 160, EX6 42), `test_W_D17_nhb2plus_baselines_plan`, `test_W_D17_n4_start_accepts_committed_plan_with_matching_hash`, `test_W_D17_n4_start_refuses_hash_mismatch`, `test_W_D17_n4_start_refuses_commit_not_older_than_manifest`, `test_W_D17_n4_start_refuses_uncommitted_plan`, `test_W_D17_n4_start_refuses_plan_modified_after_commit` (Q3-37) |
| W-D18 | I-D21; Q3-35 | G4D `test_W_D18_run_root_named_by_item`, `test_W_D18_base_dir_read_only_after_g6b` (znacznik `G6B_FROZEN.json`) |
| W-D19 | I-D22; Q3-36 | G4D `test_W_D19_s23_reads_only_cellcode_columns`, `test_W_D19_s23_refuses_file_without_cellcodes` (Q3-38) |
| W-D7 | bez zmian | jak runda G4d |

Usunięte: `test_W_D17_n5_plan_committed_before_n4_and_hashed` (prawdziwe `results/**`, Q3-34),
`test_W_D11_ex4_b_class_must_be_recorded_before_run` (zastąpiony przez `test_W_D11_ex4_b_class_dates`).
Markery w testach sesji 3: 3 (Q3-37 ×1, Q3-38 ×2). Stan 2026-11-28: `experiments/tests/v006` 62 przeszło, 80 padło
(brak `p3net.v006.stages`, planów G4d, KG-f1 / KG-f2 w `v006.yaml`, `fold` w `base_strengths_path`, `run_root_for`,
S23; W-D2: brak odmowy); z G4D przechodzą 2.

## Runda G4d-3 (2026-11-28) — `SRCF` = `experiments/tests/v006/test_v006_source_fronts.py`, 32 testy (po parametryzacji)

| ID | źródło | test(y) |
|---|---|---|
| W-D17 | Q3-37 (a), runda 13 | G4D `test_W_D17_n4_start_refuses_plan_modified_after_commit` — marker zdjęty |
| W-D19 | Q3-38 (a), runda 13 | G4D `test_W_D19_s23_reads_only_cellcode_columns`, `test_W_D19_s23_refuses_file_without_cellcodes` (+ schemat czytany przed odmową) — markery zdjęte; atrapa tylko `pq.read_schema` |
| W-D20 odmowa zbioru | I-D23 `_check_dataset` | SRCF `test_W_D20_source_datasets_are_the_two_nb201_sources`, `test_W_D20_non_source_dataset_refused_before_data_access` (6 zbiorów × z / bez substratu) |
| W-D20 `source_seed` | I-D23, R6-C | SRCF `test_W_D20_missing_source_seed_refused` (×2), `test_W_D20_source_seed_from_config_passed_to_substrate` (2 zbiory × 2 seedy) |
| W-D20 front | I-D23 (`nondominated` v005) | SRCF `test_W_D20_independent_front_of_fixture` (kontrola atrapy), `test_W_D20_front_equals_independent_nondominated_set` (×2), `test_W_D20_front_equals_v005_nondominated`, `test_W_D20_enumeration_order_and_invalid_cells_not_queried` |
| W-D20 liczności | I-D23 | SRCF `test_W_D20_counts_enumerated_and_valid` (12 / 10) |
| W-D20 plik, sha256 | I-D23 „Wyjście”, I-B6 | SRCF `test_W_D20_file_name_fields_and_sha256` (×2), `test_W_D20_sha256_changes_with_front`, `test_W_D20_default_out_dir_is_reference_fronts`, `test_W_D20_other_dataset_file_not_a_conflict` |
| W-D20 nadpisanie | I-D23; Q3-40 | SRCF `test_W_D20_existing_file_refused_without_overwrite` (+ zapis atomowy: brak plików tymczasowych) |
| W-D20 przestrzeń | I-D23; Q3-39 | SRCF `test_W_D20_space_built_from_space_config` |
| W-D20 `indicator_traces` | W-D20 ost. zdanie | **bez testu** (Q3-42) |

Markery: G4D 0; SRCF 11 funkcji z Q3-39 (jedna też z Q3-40). Stan 2026-11-28: `experiments/tests/v006` 63 przeszło,
82 padło, 29 błędów — błędy i porażki SRCF: brak `scripts.v006_build_source_fronts`; G4D bez zmian (2 przechodzą).

## Runda G4d-4 (2026-11-28) — `SRCF` 40 testów (po parametryzacji)

| ID | źródło | test(y) |
|---|---|---|
| W-D20 odmowa zbioru | I-D23; §13.10 | SRCF `test_W_D20_non_source_dataset_refused_before_data_access` — zmieniony: `space=None`, konfiguracja z tym samym `dataset` |
| W-D20 zgodność `dataset` | §13.10, Q3-41 (a) | SRCF `test_W_D20_dataset_mismatch_with_space_config_refused` (3 pary × z / bez substratu) — **nowy** |
| W-D20 `source_seed` | I-D23, R6-C | SRCF `test_W_D20_missing_source_seed_refused` (×2), `test_W_D20_source_seed_from_config_passed_to_substrate` (×4) |
| W-D20 przestrzeń | §13.10, Q3-39 (b) | SRCF `test_W_D20_space_none_built_from_space_config` (zastępuje `…_space_built_from_space_config`), `test_W_D20_given_space_not_rebuilt` — **nowy** |
| W-D20 front | I-D23 | SRCF `test_W_D20_independent_front_of_fixture`, `test_W_D20_front_equals_independent_nondominated_set` (×2), `test_W_D20_front_equals_v005_nondominated`, `test_W_D20_enumeration_order_and_invalid_cells_not_queried` |
| W-D20 liczności | I-D23 | SRCF `test_W_D20_counts_enumerated_and_valid` |
| W-D20 plik, sha256 | I-D23; §13.10 pola | SRCF `test_W_D20_file_name_fields_and_sha256` (×2; + `search_space`, `substrate`, `objectives` dosłownie), `test_W_D20_sha256_changes_with_front`, `test_W_D20_other_dataset_file_not_a_conflict` |
| W-D20 sygnatura | §13.10 | SRCF `test_W_D20_default_out_dir_and_overwrite_in_signature` (zastępuje `…_default_out_dir_is_reference_fronts`; `overwrite`, `space`, `substrate` nazwane) |
| W-D20 nadpisanie | §13.10, Q3-40 (a) | SRCF `test_W_D20_existing_file_refused_without_overwrite` (`FileExistsError`), `test_W_D20_explicit_overwrite_false_refused` — **nowy** |
| W-D20 `indicator_traces` | §13.10, Q3-42 | autor testów 1 (bez testu sesji 3) |

Atrapa przestrzeni: parametr `space=(SearchSpace, validity)`; podmiana `build_search_space_v006` tylko w teście gałęzi
`space=None` i w strażniku „bez dostępu do danych”. Markery w testach sesji 3: 0. Stan 2026-11-28:
`experiments/tests/v006` 63 przeszło, 94 padło, 25 błędów — SRCF: brak `scripts.v006_build_source_fronts`
(przechodzi tylko kontrola atrapy); G4D bez zmian.


## Runda G4d-5 (2026-11-28) — `SRCF` 76 testów (po parametryzacji)

| ID | źródło | test(y) |
|---|---|---|
| W-D20 `source_commit` | §13.11, Q3-43; Q3-44 | SRCF `test_W_D20_source_commit_clean_tree_is_full_head_sha`, `test_W_D20_source_commit_dirty_on_modified_tracked_file` (×4 katalogi), `test_W_D20_source_commit_dirty_on_untracked_file` (×4), `test_W_D20_source_commit_dirty_on_staged_uncommitted_change`, `test_W_D20_source_commit_clean_when_change_outside_code_dirs` (5 ścieżek × zmiana / nowy plik; Q3-45 (i)), `test_W_D20_dirty_suffix_does_not_change_front_or_sha256` — **nowe**, tymczasowe repo git |
| W-D20 strażnik G6a | §13.11 `stages.check_front_for_hash` | SRCF `test_W_D20_check_front_for_hash_accepts_valid_file`, `test_W_D20_check_front_for_hash_refuses_dirty`, `test_W_D20_check_front_for_hash_refuses_bad_commit_format` (×9), `test_W_D20_check_front_for_hash_refuses_sha256_mismatch` (×3), `test_W_D20_built_front_on_clean_repo_passes_check_and_dirty_fails` (Q3-44) — **nowe** |
| W-D20 plik | §13.11 | SRCF `test_W_D20_file_name_fields_and_sha256` (×2) — **zmieniony**: `source_commit` ma format `[0-9a-f]{40}(-dirty)?` |

Markery w testach sesji 3: SRCF 7 funkcji (22 testy) z Q3-44; reszta 0. Stan 2026-11-28: `experiments/tests/v006`
63 przeszło, 130 padło, 25 błędów — brak `scripts.v006_build_source_fronts` i `p3net.v006.stages`.


## Runda G4d-6 (2026-11-28) — `SRCF` 84 testy (po parametryzacji)

| ID | źródło | test(y) |
|---|---|---|
| W-D20 `source_commit` | §13.12 Q3-44 | 7 funkcji (22 testy) z rundy G4d-5 — marker zdjęty; SRCF `test_W_D20_source_commit_helper_matches_file_field` (czyste / brudne) — **nowy** |
| W-D20 sygnatura | §13.12 | SRCF `test_W_D20_default_out_dir_and_overwrite_in_signature` — **zmieniony**: `repo` nazwany, domyślnie korzeń repo |
| W-D20 strażnik G6a | §13.12 Q3-45 (ii), (iii) | SRCF `test_W_D20_check_front_for_hash_refuses_missing_field` (×2), `test_W_D20_check_front_for_hash_refuses_uppercase` (×4, z kontrolą małymi literami) — **nowe** |
| W-D20 katalogi `-dirty` | §13.12 Q3-45 (i) | bez zmian (`implementation/library_notes` poza `implementation/lib`) |

Markery w testach sesji 3: 0. Stan 2026-11-28: `experiments/tests/v006` 63 przeszło, 138 padło, 25 błędów — brak
`scripts.v006_build_source_fronts` i `p3net.v006.stages`.


## Runda G4d-7 (2026-11-28) — `R17` = `experiments/tests/v006/test_v006_g4d_r17.py`, 67 testów (po parametryzacji)

| ID | źródło | test(y) |
|---|---|---|
| I2-22 | §13.13, R7-A | R17 `test_I2_22_nb201_source_configs_enumerated` (10 plików), `test_I2_22_source_seed_null` (×10); SRCF `test_W_D20_source_seed_from_config_passed_to_substrate` — **zmieniony**: + `source_seed: null` → `seed=None`, `null` w pliku (×2 zbiory) |
| I2-23 | §13.13 (a); D-G7; A11a | R17 `test_I2_23_q_recorded_in_run_record` (KG q10, KG-losowy q30), `test_I2_23_ex1_grid_q_accepted_and_recorded` (×6), `test_I2_23_pilot_q_accepted` (×4), `test_I2_23_q_outside_ex1_ex2_ex4_refused_ex5`, `test_I2_23_q_in_main_run_refused`, `test_I2_23_q_for_non_kg_arm_refused` (3 pozycje × 4 ramiona), `test_I2_23_ex1_q_off_grid_refused` (2 ramiona × 6 q), `test_I2_23_pilot_q_outside_10_30_refused` (2 pozycje × 6 q) |
| I2-24 | §13.13 (a); I1-13 | R17 `test_I2_24_ex2_run_file_like_prefix_record` (V0, KG), `test_I2_24_ex2_history_is_prefix_of_b350_run` (V0, KG; Q3-46) |
| I2-26 | §13.13, R7-B | R17 `test_I2_26_n5_plan_2400_runs_main_gp_elympus`, `test_I2_26_n5_plan_without_mf_vizier_q3` |

Markery w testach sesji 3: R17 1 funkcja (2 testy) z Q3-46; reszta 0. Stan 2026-11-28 (implementacja G4d runda 1):
`experiments/tests/v006` 261 przeszło, 34 padło, 513 s; wszystkie porażki w R17 i dotyczą rundy 2 implementacji:
brak `"v006"["q"]` (8), brak odmowy q spoza siatki (24), brak `"v006"["prefix_of"]` (2). SRCF 86 / 86 przechodzi.

## Runda G4d-8 (2026-11-28) — `R17` 67 testów, bez nowych

| ID | źródło | test(y) |
|---|---|---|
| I2-24 | §13.14 Q3-46 | R17 `test_I2_24_ex2_history_is_prefix_of_b350_run` (V0, KG) — marker zdjęty, docstring wg §13.14 |
| I2-24 | §13.14 Q3-47 | R17 `test_I2_24_ex2_run_file_like_prefix_record` (V0, KG) — **zmieniony**: + `"v006"["budget"]` = `"v006"["evaluations_used"]` = 100 |

Markery w testach sesji 3: 0.


## Runda G4d-9 (2026-11-28) — `R17` 86 testów (po parametryzacji)

| ID | źródło | test(y) |
|---|---|---|
| I2-28 (c) | §13.15 | R17 `test_I2_28_q_from_strengths_file_without_params_q` (KG, KG-f1, KG-f2 → q*; KG-losowy → q_r*; × 2 pliki sił (20, 30) i (5, 75)), `test_I2_28_q_none_for_arms_without_q` (V0, weak, bad, V0-v005-order), `test_I2_28_q_none_for_mo_ls_on_v006_space` (Q3-48), `test_I2_28_params_q_overrides_strengths_file` (EX1 KG-losowy 50, EX2 KG 30, EX4 KG 10, EX4 KG-losowy 10), `test_I2_28_q_key_in_ex2_prefix_file` (V0 → `None`, KG → 10; plik EX2 i run odniesienia b = 350) — **nowe** |
| oracle-KG | I2-25, R5-B | bez testu `"v006"["q"]` (runda modułu oracle) |

Markery w testach sesji 3: R17 1 test (Q3-48). Stan 2026-11-28 (implementacja G4d runda 2): R17 71 przeszło,
15 padło — wszystkie porażki to brak klucza `"v006"["q"]` przy runach bez `params.q` (14) i brak `"v006"` w pliku
MO-LS (1, Q3-48); testy rund G4d-7 i G4d-8 przechodzą.

## Runda G4d-10 (2026-11-28) — `R17` 86 testów, bez nowych

| ID | źródło | test(y) |
|---|---|---|
| I2-28 (c), MO-LS | §13.15 (poprawka, runda 20), W-H1 | R17 `test_I2_28_q_none_for_mo_ls_on_v006_space` → `test_I2_28_mo_ls_file_has_no_v006_record` — **zmieniony**: brak klucza `"v006"`, marker Q3-48 zdjęty |

Markery w testach sesji 3: 0.

## Runda G4d-11 (2026-11-28) — `R17` 88 testów (po parametryzacji)

| ID | źródło | test(y) |
|---|---|---|
| I2-28 (c), weak / bad | §13.15 (poprawka, runda 21) | R17 `test_I2_28_q_from_strengths_file_without_params_q` — **zmieniony**: + weak, bad → q* (× 2 pliki sił (20, 30), (5, 75)); `test_I2_28_q_none_for_arms_without_q` — **zmieniony**: tylko V0, V0-v005-order |

Markery w testach sesji 3: 0.

## Runda G4d-12 (2026-11-29) — nowy plik `R26` = `experiments/tests/v006/test_v006_g4d_r26.py`, 22 testy

| ID | źródło | test(y) |
|---|---|---|
| ~~W-H9~~ → W-H10 (§13.18; numer — Q3-49, runda G4d-13) | I1-17 (c), G0-6, I-H5, I-S8, W-H4 | R26 `test_W_H9r26_nb201_space_is_a_cell_and_checker_works` (kontrola sprawdzacza ścieżki i `CELL_EDGES`), `test_W_H9r26_run_reaches_substrate_with_shadow_all` (6: b = 350 ewaluacji, `shadow = "all"`), `test_W_H9r26_substrate_gets_only_domain_values` (6), `test_W_H9r26_nb201_substrate_never_gets_cell_without_path` (3: (a)), `test_W_H9r26_queries_equal_evaluations_plus_shadow` (6: (b); II-Plus 0 cieni — Q3-50) — **nowe**; NB201 cifar10-valid i II-Plus × V0, KG, KG-losowy, seed 122 |

Stan 2026-11-29: R26 22 przechodzą (11,7 s). Markery w testach sesji 3: 0.

## Runda G4d-13 (2026-11-29) — `R26` 22 testy, nazwy zmienione

| ID | źródło | test(y) |
|---|---|---|
| W-H10 (§13.18 po poprawce, runda 27; Q3-49) | I1-17 (c), G0-6, I-H5, I-S8, W-H4 | R26 `test_W_H10_nb201_space_is_a_cell_and_checker_works`, `test_W_H10_run_reaches_substrate_with_shadow_all` (6), `test_W_H10_substrate_gets_only_domain_values` (6), `test_W_H10_nb201_substrate_never_gets_cell_without_path` (3: (a)), `test_W_H10_queries_equal_evaluations_plus_shadow` (6: (b)) — **zmienione nazwy** (`test_W_H9r26_*` → `test_W_H10_*`) i docstringi; treść bez zmian |

Uwaga Q3-50 (a), runda 27: równość (b) zostaje dla obu przestrzeni. Na II-Plus ścieżka cienia niesprawdzona — atrapa
dała 0 ewaluacji cieniowych w 3 runach (V0, KG, KG-losowy; b = 350, seed 122), więc (b) sprawdza tam tylko brak zapytań
spoza rozliczenia. Rozliczenie cieni sprawdzone na NB201 (224 / 230 / 49 ewaluacji cieniowych).

Stan 2026-11-29: R26 22 przechodzą. Markery w testach sesji 3: 0.

## Runda R9-1 (2026-11-29) — nowy plik `R9` = `experiments/tests/v006/test_v006_r9.py`, 51 testów

| ID | źródło | test(y) |
|---|---|---|
| W-D23 (a) | I-D26, §13.19 | R9 `test_W_D23_check_base_measurement_before_first_query` (calibrate, measure), `test_W_D23_instance_outside_nb201_sources_refused_without_queries` |
| W-D23 (b) | I-D26, §13.11 | R9 `test_W_D23_dirty_tree_refused` (2 tryby × zmiana śledzona / nieśledzona w `implementation/lib`; zakres — Q3-55) |
| W-D23 (c) | I-D26, I-D24, R9-B | R9 `test_W_D23_calibrate_file_equals_calibrate_n_plus_source_commit`, `test_W_D23_calibrate_n_kal_none_writes_file_and_nonzero_exit`, `test_W_D23_calibrate_n_kal_set_exit_zero` (kontrola) |
| W-D23 (d) | I-D26, D-G4a | R9 `test_W_D23_measure_refused_without_valid_calibration` (brak pliku, inny commit, `n_kal = None`, brak c przy n_kal) |
| W-D23 (e) | I-D26, I-D25, R9-H, A10 | R9 `test_W_D23_measure_c_from_calibration_at_n_kal`, `test_W_D23_measure_contexts_are_prefix_of_list_6060`, `test_W_D23_measure_files_with_c_and_source_commit`, `test_W_D23_pilot_base_holds_d_of_the_other_source` (×2) |
| W-D24 (a) | I-D27 | R9 `test_W_D24_targets_manifest_accepted`, `test_W_D24_targets_manifest_any_deviation_refused` (15), `test_W_D24_targets_manifest_missing_field_refused` (4) |
| W-D24 (b) | I-D27, A8-I, R7-A, I-D21 | R9 `test_W_D24_targets_plan_60_runs`, `test_W_D24_tgt_spaces_copy_source_config_with_item_tgt` (×2), `test_W_D24_targets_plan_manifest_passes_guard`, `test_W_D24_targets_run_root_commit_tgt` (Q3-53) |
| W-D24 (c) | I-D27, A11a | R9 `test_W_D24_items_without_tgt_and_unchanged` (klucze EX1–EX6, sha256 `ITEMS` sprzed R9) |
| W-D24 (d) | I-D27, §13.11 | R9 `test_W_D24_targets_check_fronts_before_traces`, `test_W_D24_targets_file_fields`, `test_W_D24_targets_missing_run_refused_with_name` (×2), `test_W_D24_targets_duplicate_run_refused_with_name` (×2) |

Poza zakresem T3 (autor testów 1): I-D24 `calibrate_n` (W-D21), I-D25 c per cel (W-D22), `targets_from_traces(…, seeds=)`
i mediany celów (część lib W-D24).

Markery w testach sesji 3: R9 — Q3-51 (19 testów), Q3-52 (21), Q3-53 (1), Q3-54 (6); bez markera 4. Stan 2026-11-29 przed
implementacją R9: 1 przechodzi (`ITEMS`), 50 pada albo kończy się błędem (brak skryptów, `check_targets_manifest`,
plików planu i przestrzeni TGT; `run_root_for` odmawia `TGT`).

## Runda R9-2 (2026-11-29) — `R9` 70 testów (po parametryzacji), §13.20

| ID | źródło | test(y) |
|---|---|---|
| W-D23 (a) | I-D26, §13.20 Q3-51 (b) | R9 `test_W_D23_check_base_measurement_before_first_query` (2; + strażnik „atrapy dostały zapytania”), `test_W_D23_instance_outside_nb201_sources_refused_without_queries` (2, Q3-56) — **zmienione** (wywołanie `calibrate_nb201` / `measure_nb201(*, substrates, out_dir, repo)`) |
| W-D23 (b) | I-D26, §13.20 Q3-55 (a) | R9 `test_W_D23_dirty_tree_refused` (16 = 2 tryby × śledzony / nieśledzony × 4 `FRONT_CODE_DIRS`) — **zmieniony**; `test_W_D23_change_outside_code_dirs_not_refused` (5 ścieżek spoza katalogów kodu) — **nowy** |
| W-D23 (c) | I-D26, I-D24, Q1-68 | R9 `test_W_D23_calibrate_file_equals_calibrate_n_plus_source_commit` (odniesienie `calibrate_n` w fixture modułu, `context_seed=6060`, `graph_replica=777`; + brak zapisu poza `out_dir`), `test_W_D23_calibrate_n_kal_none_writes_file` — **zmienione**; `test_W_D23_main_calibrate_exit_code` (kod ≠ 0 przy `n_kal = None`, 0 przy 4), `test_W_D23_main_measure_exit_code` — **nowe**; `test_W_D23_calibrate_n_kal_set_exit_zero` — **usunięty** (zastąpiony testem `main`) |
| W-D23 (d) | I-D26, D-G4a, Q1-69 | R9 `test_W_D23_measure_refused_without_valid_calibration` (4) — **zmieniony** (wywołanie) |
| W-D23 (e) | I-D26, I-D25, R9-H, A10, §13.20 | R9 `test_W_D23_measure_c_from_calibration_at_n_kal`, `test_W_D23_measure_contexts_are_prefix_of_list_6060`, `test_W_D23_measure_files_with_c_and_source_commit` (+ zwrócone ścieżki pod `out_dir`, brak zapisu poza `out_dir`, także prawdziwego `results/v006/base`), `test_W_D23_pilot_base_holds_d_of_the_other_source` (2; `base_strengths_path(…, root=out_dir)`) — **zmienione** |
| W-D24 (a), (d) | I-D27, Q3-52 (a), Q3-54 (a) | jak w R9-1 — markery zdjęte |
| W-D24 (b) | I-D27, Q3-53 | R9 `test_W_D24_targets_run_root_commit_tgt` — **zmieniony**: `<commit>-tgt`, `"tgt"` w `RUN_ROOT_ITEMS`; marker zdjęty |

Markery w testach sesji 3: R9 — Q3-56 (2 testy). Stan 2026-11-29 przed implementacją R9: 1 przechodzi (`ITEMS`),
69 pada albo kończy się błędem (brak skryptów, `calibrate_n`, `check_targets_manifest`, plików planu i przestrzeni TGT;
`RUN_ROOT_ITEMS` bez `"tgt"`). Czas pliku dziś ~124 s (przekroczenie ~30 s dopuszczone, §13.20).

## Runda R9-3 (2026-11-29) — `R9` 70 testów, bez zmian treści

| ID | źródło | test(y) |
|---|---|---|
| W-D23 (a) | I-D26, §13.20 (dopisek Q3-56 (a), runda 34) | R9 `test_W_D23_instance_outside_nb201_sources_refused_without_queries` (2) — marker Q3-56 zdjęty; Q3-56 rozstrzygnięte |

Markery w testach sesji 3: 0.

## Runda R9-4 (2026-11-30) — §13.21; `R9` 119 testów (było 70), `HARN` +44

| ID | źródło | test(y) |
|---|---|---|
| I2-29 | §13.21 | R17 `test_I2_22_nb201_source_configs_enumerated` — **zmieniony**: 12 plików zamiast 10, obie nazwy `v006_tgt__*` wymagane; `_nb201_source_cfg_files` obejmuje `tgt`, więc `test_I2_22_source_seed_null` ma 2 nowe przypadki (asercje bez zmian) |
| I2-30 (a) | §13.21 | R9 `test_I2_30_run_item_tgt_accepted` (4: 2 źródła × seed 182, 211), `test_I2_30_run_item_tgt_refused` (30: 15 odstępstw — metoda 3, instancja 3, seed 5, b 3, `fold` 1 — × `run_item` / `run_single_v006` bez zapytań) — **nowe** |
| I2-31 (a) | §13.21 | R9 `test_W_D24_targets_quarantine_and_other_json_ignored`, `test_W_D24_targets_quarantined_run_does_not_fill_a_gap`, `test_W_D24_targets_bad_tgt_file_refused` (10: metoda, b, seed 181 / 212 / 62 × zły plik dodany / zamiast dobrego) — **nowe** |
| I2-32 | §13.21 | R9 `test_W_D24_targets_file_fields` — **zmieniony**: `FrontAtrapa(dataset)` daje różne fronty per zbiór (dawna jedna atrapa = błąd testu), `front_sha256` = dokładnie mapa `{instancja: sha256}` (dawniej zbiór wartości) |
| I2-33 pkt 4 | §13.21 | R9 `test_W_D24_targets_dirty_repo_refused_before_reading` (3: zmiana śledzona, plik nieśledzony → `ValueError`, żaden plik frontu ani runu nie otwarty, brak pliku celów; kontrola na czystej kopii repo) — **nowy**; `_run_targets` ma argument `repo` |
| W-H9 | I2-34, R9-I (zastępuje Q3-23) | HARN `test_W_H9_no_tracked_file_in_experiments_modified` → `test_W_H9_files_of_v005_unchanged_since_f6925d70b` — **zmieniony** (6 katalogów względem `f6925d70b`, każdy z plikami w tym commicie); `test_W_H9_negative_control_base_file_change_detected` (36: 6 katalogów × zmieniony / usunięty / przeniesiony × drzewo / po commicie), `test_W_H9_negative_control_newer_files_not_detected` (8) — **nowe**; R26: opis W-H9 w docstringu modułu |

Markery w testach sesji 3: 0.

## Runda R11-1 (2026-11-30) — §13.22; `R9` 105 testów (było 119), nowy `R11` = `experiments/tests/v006/test_v006_r11.py`, 48

| ID | źródło | test(y) |
|---|---|---|
| W-D28 (tryb) | I-D35 | R11 `test_W_D28_calibrate_function_removed`, `test_W_D28_main_refuses_calibrate` |
| W-D28 (n_kal) | I-D35, R11-B | R11 `test_W_D28_measure_works_without_n_kal_file`, `test_W_D28_existing_n_kal_file_not_read` |
| W-D28 (c, konteksty) | I-D35, I-D31, I-D32, R11-D | R11 `test_W_D28_c_from_calibrate_c_quantile_per_source_and_objective` (2), `test_W_D28_same_pair_contexts_for_c_and_d`, `test_W_D28_sigma_of_c_equals_sigma_of_d` (Q3-57) |
| W-D28 (plik) | I-D35 | R11 `test_W_D28_file_c_quantile` (Q3-58), `test_W_D28_file_context_seed_and_n_contexts` (Q3-61, R11-2); `"c"`: R9 `test_W_D23_measure_files_with_c_and_source_commit` |
| W-D28 (odmowy, zapis, bazy) | I-D35 „jak w I-D26”, §13.20 | R9 `test_W_D23_dirty_tree_refused` (8), `test_W_D23_change_outside_code_dirs_not_refused` (5), `test_W_D23_bad_substrates_keys_refused_without_queries` (6), `test_W_D23_check_base_measurement_before_first_query`, `test_W_D23_measure_files_with_c_and_source_commit`, `test_W_D23_pilot_base_holds_d_of_the_other_source` (2) |
| W-D29 | I-D36, SP2, R11-B, R11-F, R11-I | R11 `test_W_D29_*` (38), w tym `test_W_D29_decimal_budget` (3, Q3-60) |

**Zmienione w R9** (6 funkcji, wszystkie przez wspólne `_call` bez trybu i atrapę `graph.pair_contexts` w `env`):
`check_base_measurement_before_first_query` (tylko `measure`, 2 → 1); `instance_outside_nb201_sources_refused_without_queries` →
`bad_substrates_keys_refused_without_queries` (2 → 6: także klucz brakujący, nadmiarowy, pełne nazwy, pusta mapa);
`dirty_tree_refused` (16 → 8, bez `calibrate`); `change_outside_code_dirs_not_refused` (przez `measure`);
`measure_files_with_c_and_source_commit` (c = podane do `measure_source`, nie z pliku n_kal);
`pilot_base_holds_d_of_the_other_source` (tylko fixture `measured` bez pliku n_kal). Szum atrapy `AtrapaNB201`: rozdzielczość
2⁻³³ zamiast 1/2000 (bez remisów szumu).

**Usunięte z R9** (6 funkcji, 9 przypadków; §13.22 zastępuje W-D23 w częściach o n_kal i trybie `calibrate`):

| test | powód |
|---|---|
| `test_W_D23_calibrate_file_equals_calibrate_n_plus_source_commit` (i fixture `calibrate_reference`) | `calibrate_n`, tryb `calibrate` i plik `n_kal__NB201.json` usunięte (I-D35, R11-E) |
| `test_W_D23_calibrate_n_kal_none_writes_file` | j.w. (R9-B zastąpione, R11-B) |
| `test_W_D23_main_calibrate_exit_code` | tryb nie istnieje; zastępuje `test_W_D28_main_refuses_calibrate` |
| `test_W_D23_measure_refused_without_valid_calibration` (4) | `measure` nie wymaga pliku n_kal; zastępuje `test_W_D28_measure_works_without_n_kal_file` |
| `test_W_D23_measure_c_from_calibration_at_n_kal` | c z `calibrate_c_quantile`; zastępuje `test_W_D28_c_from_calibrate_c_quantile_per_source_and_objective` |
| `test_W_D23_measure_contexts_are_prefix_of_list_6060` | konteksty `pair_contexts` (R11-B); zastępuje `test_W_D28_same_pair_contexts_for_c_and_d` |

**W-D21:** w `experiments/tests/v006` brak testów W-D21; wszystkie są w `test_r9_calibration.py` (autor testów 1), nietknięte.
W-D24 bez zmian. Poza zakresem T3: W-D25, W-D26, W-D27.

Markery w testach sesji 3: 4 funkcje, 6 przypadków (Q3-57, Q3-58, Q3-59, Q3-60).

## Runda R11-2 (2026-11-30) — odpowiedzi Q3-57–Q3-61; `R11` 48 testów (bez zmiany liczby)

| ID | źródło | zmiana |
|---|---|---|
| W-D28 (c) | Q3-57 (a) | `test_W_D28_sigma_of_c_equals_sigma_of_d`: marker zdjęty, asercje bez zmian |
| W-D28 (plik) | Q3-58 (a) | `test_W_D28_file_c_quantile`: marker zdjęty, asercje bez zmian |
| W-D28 (plik) | Q3-59 | `test_W_D28_file_n_noise_cases` (i pomocnik `_noise_cases`) **usunięty**: pole `"n_noise_cases"` usunięte decyzją autora |
| W-D28 (plik) | Q3-61 | `test_W_D28_file_context_seed_and_n_contexts` — **nowy**: manifest pliku `measure__NB201__<dataset>.json` |
| W-D29 | Q3-60 (a) | `test_W_D29_decimal_budget` (3): marker zdjęty, asercje bez zmian |

Markery w testach sesji 3: 0.

## Runda R13-1 (2026-11-30) — §13.23, §13.24; nowy `R13` = `experiments/tests/v006/test_v006_r13.py`, 36 funkcji, 123 przypadków

| ID | źródło | test(y) |
|---|---|---|
| W-D32 | I-D39, I-D40, R12-A | R13 `test_W_D32_oracle_run_uses_strengths_and_q_of_oracle_file` (2), `test_W_D32_oracle_reads_only_oracle_file` (3), `test_W_D32_other_graph_arms_do_not_read_oracle_file` (4), `test_W_D32_oracle_refuses_bad_file_before_first_evaluation` (6), `test_W_D32_bridge_other_arms_refuse_real_oracle_file` (4), `test_W_D32_kg_run_refuses_oracle_file_in_base_place`; sama flaga: G4D `test_W_D2_*` |
| W-D33 | R12-C | R9 `test_W_D23_pilot_base_holds_d_of_the_other_source` (2) — **zmieniony**: `q_star = q_r_star = 30` zamiast `None` (I-D26 zastąpione); R13 `test_W_D33_kg_in_ex5_has_nonempty_graph` (4) |
| W-D34 | I-D41, D-Q1, I-H5 | R13 `test_W_D34_method_config`, `test_W_D34_gate_runs_to_budget_on_fake_substrate` (3), `test_W_D34_codec_indices_inside_values_outside` (3), `test_W_D34_invalid_cell_costs_no_evaluation` (3), `test_W_D34_deterministic_at_seed` (3) |
| W-D34 (`is_valid`) | R12-D | R13 `test_W_D34_v005_is_valid_agrees_on_iiplus` (rozbieżność = stop do autora) |
| W-D34 (tor G) | I-D41, A11a, R3-Q3 | R13 `test_W_D34_gate_kind_is_not_a_track_g_kind`, `test_W_D34_track_g_arms_unchanged`, `test_W_D34_existing_plans_same_counts_without_gate` (5), `test_W_D34_gate_is_not_on_a11a` (5), `test_W_D34_gate_run_on_a11a_item_refused` (2); `ITEMS`: R9 `test_W_D24_items_without_tgt_and_unchanged` |
| W-D35 | I-D42, A8-II, S19, R7-B, R12-B | R13 `test_W_D35_iiplus_plan_120_positions`, `test_W_D35_spaces9_plan_1080_positions`, `test_W_D35_spaces9_are_v005_search_spaces`, `test_W_D35_plan_names_distinct_and_configs_exist` (2), `test_W_D35_run_root_q3`, `test_W_D35_n5_plan_unchanged` |
| W-D36 | I-D43, R3-Q3 | R13 `test_W_D36_manifest_accepted`, `test_W_D36_manifest_any_deviation_refused` (15), `test_W_D36_manifest_missing_field_refused` (4), `test_W_D36_q3cost_not_in_items`, `test_W_D36_q3cost_spaces_two_nb201_sources`, `test_W_D36_run_item_accepted` (6), `test_W_D36_run_item_refused` (24), `test_W_D36_report_has_exactly_four_fields` |
| W-D37 | I-D44, R12-D | R13 `test_W_D37_budget_stop_reason_in_record` (3), `test_W_D37_collapse_is_a_normal_run_not_a_failure` (3), `test_W_D37_short_run_same_format` (3), `test_W_D37_surrogate_refits_recorded` (2) |

Poza zakresem T3: W-D30, W-D31. Bez testu: licznik awarii potoku (Q3-68), plan i run root Q3COST (Q3-66), run root `spaces9` (Q3-65),
przepisanie `q_star` z bazy celu przy zapisie pliku oracle (I-D40: sterownik pomiaru oracle nienazwany; testowane q czytane z pliku).
Dwa istniejące testy do zmiany po decyzji (Q3-64). Testów nie uruchamiano (brak implementacji), tylko `py_compile`.

Markery w testach sesji 3: 14 funkcji, 71 przypadków (Q3-62–Q3-67).

## Runda R13-2 (2026-12-01) — odpowiedzi Q3-62–Q3-68, W-D28 (jedno API); `R13` 41 funkcji, 132 przypadków (było 123)

| ID | źródło | zmiana |
|---|---|---|
| W-D32 | Q3-62, Q3-63 | R13: `oracle_dir` podawany zawsze, katalog niezależny od `base_dir`; `test_W_D32_oracle_dir_default` — **nowy** |
| W-D35 | Q3-65, Q3-66 | R13 `test_W_D35_run_root_q3` (1 → 3: `q3`, `q3s9`, `q3cost`); `test_W_D35_spaces9_are_v005_search_spaces` + końcówka `_v005` |
| W-D28 | decyzja autora 2026-12-01 | R13 `test_W_D28_single_api_shared_by_four_substrates`, `test_W_D28_replicas_map_to_their_source_and_seed`, `test_W_D28_no_api_before_guards` (3), `test_W_D28_given_substrates_create_no_api` — **nowe** |
| W-D28 (plik) | I2-35 | R9 `test_W_D23_measure_files_with_c_and_source_commit`: asercja `"n_kal" not in doc` |
| W-H1 | Q3-64, I-D41 | HARN `test_W_H1_v006_kinds_go_through_build_v006_method` — **zmieniony**: plik `v006_p3net_gate_q.yaml` poza warunkiem `kinds <= V006_METHODS`; że metoda nie należy do `V006_METHODS`: R13 `test_W_D34_gate_kind_is_not_a_track_g_kind` |
| I2-22 | Q3-64, I-D43 | R17 `test_I2_22_nb201_source_configs_enumerated` — **zmieniony**: 14 zamiast 12, `_nb201_source_cfg_files` obejmuje `q3cost__*` (`test_I2_22_source_seed_null` + 2 przypadki po dodaniu plików); pozostałe asercje bez zmian |
| W-D36, W-D37 | Q3-66–Q3-68 | markery zdjęte, asercje bez zmian |

Markery w testach sesji 3: 0.

## Runda R13-3 (2026-12-01) — I2-36 (b), I2-37; `R13` 44 funkcji, 142 przypadków (było 132)

| ID | źródło | zmiana |
|---|---|---|
| W-D36 | I2-37 | R13 `_q3c_cfg(source, **over)`; `test_W_D36_run_item_refused`: przypadki `instance_*` (6) podmieniają pole `instance` konfiguracji `q3cost__NB201-cifar100`; liczba przypadków bez zmian (24) |
| W-D37 | I2-36 (b), D-Q7, I-G2, I-G3 | R13 `test_W_D37_gate_fields_in_full_and_short_record` (6), `test_W_D37_gate_counts_on_known_gate` (2), `test_W_D37_alpha_trace_rule` (2) — **nowe** |

Pomocnik `_gate_run`: obserwator w `P3NetQuantileGate.__init__`, parametry `budget`, `fake_surrogate`.
Markery w testach sesji 3: 0.
