# v006 — tabela „zdanie ↔ test” (G5; protokół v005 §4)

Status: **ZATWIERDZONA** (2026-11-27, autor projektu).

Każde zdanie artykułu, które opisuje działanie metody lub benchmarku v006, ma test, który by nie przeszedł, gdyby
zdanie było fałszywe. Zdanie bez testu nie trafia do artykułu albo dostaje sformułowanie ostrożne i status
„niesprawdzalne testem” z uzasadnieniem. Bramka `checks` potoku v006 (`scripts/run_pipeline_v006.py`,
`cards_and_claims_v006`) wymaga, by każdy wiersz `C-…` miał test i status ✅.

Zdania są w brzmieniu roboczym (po angielsku, jak w artykule); G9 może je przeredagować, ale nie zmieni treści bez
zmiany tego pliku. Tekstu v006 jeszcze nie ma — zdania pochodzą z kart (`v006-sources/*.md`) i obejmują to, co
artykuł ma powiedzieć o metodzie. Wyniki (Results) nie należą do tej tabeli.

Ścieżki testów: `L1/` = `implementation/lib/tests/v006/level1/`, `EXP/` = `implementation/experiments/tests/v006/`,
`V5/` = `implementation/lib/tests/v005/level1/`. Uruchamianie: `implementation/experiments/.venv`,
`P3NET_NB201_DATA=implementation/experiments/data/cache`. Status ✅ = test przechodzi w przebiegu z sekcji
„Weryfikacja”; ❌ = brak testu (zdanie nie może wejść do artykułu w tym brzmieniu).

## Przejęte z v005 (V0 jest zbudowany na eLyMPuS i MO-LS z v005; kod v005 zamrożony, W-C8)

| ID | Zdanie (artykuł, sekcja) | Metoda | Test(y) | Status |
|---|---|---|---|---|
| C-21 | eLyMPuS answers a hill-climbing comparison from a stored pair when the context of its dependencies matches, and evaluates otherwise. (Methods, eLyMPuS) | V0, KG | V5/test_elympus.py::test_WE2_hit_costs_nothing_miss_costs_real_evaluations; test_WE7b_entry_orders_all_k_values_from_one_fihc_step | ✅ |
| C-22 | A stored answer that turns out wrong reveals a missing dependency, found by recursive halving; discovered dependencies are true dependencies. (Methods, eLyMPuS) | V0, KG | V5/test_elympus.py::test_WE5_recursive_ll_finds_the_missing_dependency; L1/test_elympus_kg.py::test_W_G3_rll_discovers_only_true_dependencies_with_graph | ✅ |
| C-23 | Answers are verified on a 1/x schedule, always while the VIG is empty and right after a discovery. (Methods, eLyMPuS) | V0 | V5/test_elympus.py::test_WE7_always_verify_while_vig_empty; test_WE7_verify_right_after_a_discovery; test_WE7_gap_grows_by_one_after_each_fruitless_verification | ✅ |
| C-25 | Each objective has its own VIG; unknown pairs get linkage distance + 1 (as in OLyMPuS). (Methods, eLyMPuS) | V0, KG | V5/test_elympus.py::test_WE10_separate_vig_per_objective; test_E4_unknown_pair_distance_plus_one | ✅ |
| C-32 | MO-LS: random scalarisation per round, every variable once with all values, a move only on strict improvement. (Baselines) | MO-LS | V5/test_mo_ls.py::test_WL1_new_random_start_and_new_lambda_each_round; test_WL2_WL4_one_round_each_variable_once_all_values_then_restart; test_WL3_move_only_on_strict_improvement | ✅ |

## Baza wiedzy: siła par i graf (karta grafu D-G1–D-G10, §14)

| ID | Zdanie (artykuł, sekcja) | Metoda | Test(y) | Status |
|---|---|---|---|---|
| C-V01 | The strength of a pair (g, v) is the fraction of contexts of v in which the order of two values of g flips, averaged over value pairs and symmetrised by the maximum over both directions. (Methods, knowledge base) | KG | L1/test_graph.py::test_G1_V6_hand_computed_d_rank; test_G1_V6_d_rank_matches_definition_on_random_function; test_G1_V6_d_rank_zero_across_blocks_positive_within_on_trap | ✅ |
| C-V02 | A flip counts only if the difference exceeds c times twice the seed-to-seed standard deviation; with zero noise the filter changes nothing. (Methods, knowledge base) | KG | L1/test_graph.py::test_W_G5_filter_b_ties_small_delta; test_W_G5_filter_b_sigma_zero_is_strict_nonzero; test_W_G6_sigma_zero_equals_no_filter_bytewise | ✅ |
| C-V03 | c is the smallest grid value at which at most 5 % of pairs look dependent on pure noise, calibrated per fold on source instances only, with calibration and validation on disjoint (dataset, seed) units; without such a value no default is used. (Methods, knowledge base) | KG | L1/test_graph.py::test_W_G7_calibrate_c_smallest_grid_value_meeting_alpha; test_W_G7a_no_c_meeting_alpha_returns_none; L1/test_arms.py::test_W_G7_calibration_units_disjoint_in_every_entry; test_D_G4b_calibration_plan_fcnet_per_fold; test_D_G4b_calibration_plan_fcnet_seed_halves_format | ✅ (~~❌ do czasu poprawki D-G4b~~ → poprawione 2026-11-28: szum połówek A vs B; test i kod zmienione) |
| C-V04 | The noise filter is used only to build the knowledge base, never during an optimisation run. (Methods, knowledge base) | KG | L1/test_elympus_kg.py::test_W_G8_run_code_does_not_reference_filter; test_W_G8_run_does_not_call_filter | ✅ |
| C-V05 | Pair strengths from several sources are averaged; the graph for each objective holds the q* % strongest pairs with positive strength, ties at the threshold included. (Methods, knowledge base) | KG | L1/test_graph.py::test_D_G6_combine_sources_mean; test_D_G5_only_positive_strength_pairs_ranked; test_G1_V6_tie_at_threshold_includes_all_equal; test_R2_D21_k_formula_without_ties | ✅ |
| C-V06 | q* is selected on source instances with development seeds in nested folds. (Methods, protocol) | KG | L1/test_graph.py::test_W_G10_select_q_minimum_score_and_tie_smaller; L1/test_arms.py::test_W_G10_selection_config | ✅ |
| C-V07 | No value from a target instance enters the knowledge base, its noise calibration or the choice of q. (Methods, protocol) | KG | L1/test_measures_analysis.py::test_W_G17_source_only_guard_refuses_fold_target; test_W_G17_source_only_guard_excluded_everywhere; L1/test_nb201_source.py::test_W_B7_never_queries_target_instance; EXP/test_v006_pipeline.py::test_W_C2_strengths_file_from_other_fold_or_target_refused | ✅ |
| C-V08 | The knowledge given to KG (a dependency graph measured on other instances; on NAS-HPO-Bench-II-Plus also the momentum–optimizer edge from the space definition) is an information advantage over V0 and is reported as an assumption of the method. (Methods; Limitations) | KG | L1/test_arms.py::test_W_G18_definition_edge_in_graph_arms_not_in_v0; L1/test_elympus_kg.py::test_W_G1_nonempty_graph_is_not_v0 | ✅ |

## eLyMPuS V0 i KG (karta grafu §2, D-G11, D-G11a)

| ID | Zdanie (artykuł, sekcja) | Metoda | Test(y) | Status |
|---|---|---|---|---|
| C-V09 | ~~V0 skips invalid cells without evaluating them.~~ → V0 is implemented to skip invalid cells without evaluating them; this change is not covered by an independent test. (Methods, V0; Limitations) | V0 | brak testu niezależnego (G0-6; karta §2 bez wiersza W); kod: `p3net/v006/elympus.py` (implementujący 1) | niesprawdzalne testem w v006 — decyzja autora 2026-11-27: test możliwy, nienapisany; zdanie tylko w ostrożnym brzmieniu + Limitations |
| C-V10 | ~~V0 compares the full order of all values of a k-ary variable instead of the order relative to the first valid value.~~ → V0 is implemented to compare the full order of all values of a k-ary variable; for k > 2 this change is not covered by an independent test. (Methods, V0; Limitations) | V0 | L1/test_elympus_kg.py::test_G1_V12_value_order_irrelevant_for_binary_variables (tylko k = 2, gdzie oba porządki są równe); dla k > 2 brak testu niezależnego (G1-V12) | niesprawdzalne testem w v006 dla k > 2 — decyzja autora 2026-11-27: test możliwy, nienapisany; zdanie tylko w ostrożnym brzmieniu + Limitations |
| C-V11 | When the answer about f2 comes from memory without verification, V0 does not evaluate f1 of a candidate that cannot be accepted (lazy dominance). (Methods, V0) | V0, KG | L1/test_elympus_kg.py::test_G1_V10_lazy_skip_only_in_unverified_calls | ✅ |
| C-V12 | KG writes the graph edges into the VIG of each objective before the first hill-climbing call; the remaining pairs keep the + 1 linkage penalty. (Methods, KG) | KG | L1/test_elympus_kg.py::test_W_G2_edges_seeded_into_per_objective_vig; test_W_G2_graph_edges_known_at_first_fihc_call; test_W_G2_unknown_pairs_get_plus_one_linkage_penalty | ✅ |
| C-V13 | Verification follows the 1/x schedule of V0; only the “empty VIG” rule changes: it counts discovered dependencies only and is switched off from the third call when the graph is not empty. (Methods, KG) | KG | L1/test_elympus_kg.py::test_W_G3_one_over_x_schedule_same_as_v005_except_empty_rule; test_W_G4_empty_vig_rule_active_method; test_W_G4a_seeded_edges_do_not_count_as_nonempty_vig; test_W_G4a_first_two_kg_calls_decide_like_v0 | ✅ |
| C-V14 | With an empty graph KG follows exactly the trajectory of V0. (Methods, KG) | KG | L1/test_elympus_kg.py::test_W_G1_empty_graph_history_equals_v0; L1/test_arms.py::test_W_G1_kg_without_positive_pairs_equals_v0 | ✅ |
| C-V15 | All eLyMPuS arms differ from V0 only in the graph (or, for the sensitivity arm, the value order). (Methods, arms) | all eLyMPuS arms | L1/test_arms.py::test_W_G22_graph_arms_differ_from_v0_only_in_graph; test_W_G22_v005_order_differs_only_in_value_order; test_W_G22_built_method_equals_direct_construction | ✅ |
| C-V16 | No arm skips verification of answers from memory. (Methods, arms) | all | L1/test_arms.py::test_W_G20_arms_list_has_no_nkg; test_W_G20_guard_refuses_nkg_any_spelling | ✅ |

## Ramiona kontrolne (karta grafu §2, D-G9, R2-D12, R2-D20)

| ID | Zdanie (artykuł, sekcja) | Metoda | Test(y) | Status |
|---|---|---|---|---|
| C-V17 | KG-random uses a uniformly random graph with the edge count of q_r*, drawn per run from a separate random stream. (Methods, controls) | KG-random | L1/test_graph.py::test_W_G12_random_graph_exact_edge_count_and_determinism; test_W_G12_random_graph_uniform_over_pairs; L1/test_arms.py::test_W_G12_random_arm_per_run_stream || ~~❌ do poprawki R2-D20a (2026-11-28): kod i `test_W_G12_q_r_star_equal_q_star_same_config_as_kg` kodują KG-losowy = KG przy q_r* = q*; zdanie prawdziwe po poprawce~~ → ✅ (G4d, 2026-11-28: I-D1 wdrożone przez I1, test W-D1 zielony; przebieg autora kart) |
| C-V18 | The weak and bad graphs swap 10 % and 50 % of the KG edges with unknown pairs, keeping the density. (Methods, controls) | weak, bad | L1/test_graph.py::test_W_G11_perturbed_graph_density_and_swap_count; L1/test_arms.py::test_W_G11_weak_bad_density_and_swaps; test_W_G11_weak_bad_per_run_stream | ✅ |
| C-V19 | On NAS-HPO-Bench-II-Plus the momentum–optimizer edge is in every graph arm and outside the random draw. (Methods, controls) | KG, KG-random, oracle | L1/test_arms.py::test_W_G18_definition_edge_outside_random_draw; test_W_G18_definition_edge_outside_p_plus_and_k | ✅ |
| C-V20 | MO-LS runs the v005 code unchanged on the same seeds. (Baselines) | MO-LS | L1/test_arms.py::test_W_G19_mols_config_v005_except_seed_space_budget; test_W_G19_mols_history_identical_to_v005; EXP/test_v006_pipeline.py::test_W_C3_mo_ls_config_is_v005_unchanged | ✅ |

## Miary, analiza i logi (karta grafu D-G12–D-G16, §5)

| ID | Zdanie (artykuł, sekcja) | Metoda | Test(y) | Status |
|---|---|---|---|---|
| C-V21 | The main measure is the number of evaluations until HV reaches its target or IGD+ falls to its target, whichever comes first, with targets at 100, 200 and 350 evaluations; a run that misses the target within 350 evaluations scores 351. (Setup, measures) | all | L1/test_measures_analysis.py::test_W_G13_budget_to_target_first_hit_one_based; test_W_G13_budget_to_target_missing_is_351; test_W_G13_hit_after_horizon_counts_as_missing; test_W_G13a_budget_to_target_any_min_of_first_hits; test_W_G13a_main_measure_budget_keys_exact | ✅ |
| C-V22 | Results at 50–200 evaluations are prefixes of the 350-evaluation run. (Setup) | all | L1/test_measures_analysis.py::test_W_G13_prefix_values_from_b350_run | ✅ |
| C-V23 | H2′ is tested confirmatorily only after H1′ is rejected in favour of KG; otherwise it is reported descriptively without p-values. (Analysis) | — | L1/test_measures_analysis.py::test_W_G15_h2_mode_truth_table; test_W_G15_h2_report_descriptive_has_no_p_value | ✅ |
| C-V24 | The interpretation sentence is chosen only from the verdicts of H1′, H2′ and the power class. (Analysis) | — | L1/test_measures_analysis.py::test_W_G16_signature_has_exactly_three_inputs; test_W_G16_sentence_from_table_section_9 | ✅ |
| C-V25 | Every eLyMPuS run logs the source of each evaluation (start, hill climber, recursive linkage learning, mixing) and the verification call it belongs to. (Methods, logging) | eLyMPuS arms | L1/test_logging.py::test_W_G21_mechanism_log_present_from_first_run; test_W_G21_evaluation_events_match_history; test_I_L1_random_start_logged_as_init; test_W_G4_every_evaluation_has_call_number | ✅ |
| C-V26 | A shadow measurement checks answers from memory against true values outside the budget and without changing the run (first 100 evaluations on JAHS-Bench-201, whole run elsewhere). (Methods, logging) | eLyMPuS arms | L1/test_elympus_kg.py::test_W_G14_shadow_does_not_change_history; test_W_G14_first100_scope_and_all_scope; EXP/test_v006_harness.py::test_W_H4_shadow_outside_budget_and_counted; test_W_H4_substrate_queries_fully_accounted | ✅ |

## NAS-HPO-Bench-II-Plus (karta N-1)

| ID | Zdanie (artykuł, sekcja) | Metoda | Test(y) | Status |
|---|---|---|---|---|
| C-V27 | On NAS-HPO-Bench-II-Plus f1 is 100 minus the validation accuracy predicted by the benchmark's MLP after 12 epochs and f2 the training time predicted by its XGBoost model. (Setup, benchmarks) | — | L1/test_nhb2plus.py::test_W_N3_f1_is_100_minus_mlp_valid_acc_epoch12; test_W_N4_f2_is_xgboost_total_time_epoch12 | ✅ |
| C-V28 | Momentum is an ordinary variable for all methods; with Adam the surrogate receives it as inactive, so genotypes differing only in momentum under Adam cost separate evaluations, and their share is reported. (Setup, benchmarks) | all | L1/test_nhb2plus.py::test_W_N5_functional_key_merges_only_adam_momentum_variants; test_W_N6_momentum_reaches_surrogate_input_for_sgd_rmsprop; L1/test_logging.py::test_I_L2_run_record_counts_functional_duplicates | ✅ |
| C-V29 | The benchmark runs in its own Python environment behind a process bridge, pinned to an API commit and to the hashes of its model files, and is deterministic. (Setup, reproducibility) | — | L1/test_nhb2plus.py::test_W_N9_bridge_query_equals_direct_query_in_iiplus_env; test_W_N12_manifest_pins_card_commit_and_model_hashes; test_W_N7_deterministic_in_process_and_across_fresh_processes | ✅ |
| C-V30 | HV bounds for f2 come from the published training data and were fixed with a hash before any run. (Setup, measures) | — | L1/test_nhb2plus.py::test_W_N11_hv_bounds_file_matches_recorded_hash; test_W_N11_load_hv_bounds_format | ✅ |

## Źródła NB201 (§11.1)

| ID | Zdanie (artykuł, sekcja) | Metoda | Test(y) | Status |
|---|---|---|---|---|
| C-V31 | For the NB201 target the knowledge base comes from CIFAR-100 and ImageNet16-120 at 200 epochs, with f1 the validation error and f2 the Edge GPU energy of the same dataset from HW-NAS-Bench; CIFAR-10 is never used. (Setup, sources) | KG | L1/test_nb201_source.py::test_W_B2_f1_is_100_minus_xvalid_accuracy_at_200_epochs; test_W_B4_f2_is_energy_of_same_dataset; test_W_B1_excluded_dataset_raises_before_any_data_access | ✅ |
| C-V32 | Pair strengths on NB201 sources use seed 777, the noise level seeds 777 and 888. (Setup, sources) | KG | L1/test_nb201_source.py::test_W_B3_seed_selects_that_trial; test_W_B3_seed_outside_list_raises | ✅ |

## Bramka kwantylowa (karta `p3net-gate-quantile.md`)

| ID | Zdanie (artykuł, sekcja) | Metoda | Test(y) | Status |
|---|---|---|---|---|
| C-V33 | A mixing step is evaluated for real only if the surrogate predicts it better than the (1 − α)-quantile of the predictions for evaluated solutions on both objectives. (Methods, gate) | P3Net-quantile | L1/test_gate_quantile.py::test_W_Q2_better_on_one_objective_only_does_not_pass; test_W_Q3_equality_with_threshold_does_not_pass; test_W_Q4_threshold_is_numpy_linear_quantile_at_one_minus_alpha | ✅ |
| C-V34 | A rejected step costs no evaluation and keeps the solution; invalid candidates are never predicted nor evaluated. (Methods, gate) | P3Net-quantile | L1/test_gate_quantile.py::test_W_Q6_rejected_step_costs_nothing_and_keeps_solution; test_W_Q11_invalid_genotypes_never_predicted_nor_evaluated | ✅ |
| C-V35 | α starts at 1, decays and resets on improvement; a run stops after 1 000 iterations without a real evaluation. (Methods, gate) | P3Net-quantile | L1/test_gate_quantile.py::test_W_Q8_alpha_schedule_decay_and_reset; test_W_Q10_thousand_iterations_without_real_evaluation_stop_run | ✅ |

## Tabela par i literatura (karta `domain-graph-pairs.md`)

| ID | Zdanie (artykuł, sekcja) | Metoda | Test(y) | Status |
|---|---|---|---|---|
| C-V36 | The list of variable pairs is generated from the space definitions without opening any benchmark data. (Supplement, pair table) | — | L1/test_pairs.py::test_W_P1_pair_count_is_n_choose_2; test_W_P3_pair_list_opens_no_table_or_surrogate | ✅ |
| C-V37 | The literature state of a pair is the majority over papers, not claims; a tie gives “no source”, never “independent”, and dissenting papers are flagged. (Supplement, pair table) | — | L1/test_pairs.py::test_W_P8_votes_counted_per_paper_not_per_claim; test_W_P8_majority_with_conflict_flag; test_W_P9_no_papers_gives_no_source | ✅ |
| C-V38 | Agreement between the two coders is Cohen's κ computed before discussion. (Supplement, pair table) | — | L1/test_pairs.py::test_W_P7_kappa_known_values; test_W_P7_kappa_matches_sklearn_and_is_symmetric | ✅ |

## Protokół i potok (§11.3, §12)

| ID | Zdanie (artykuł, sekcja) | Metoda | Test(y) | Status |
|---|---|---|---|---|
| C-V39 | Every arm runs 60 seeds (122–181) at a budget of 350 evaluations on ten target instances, ~~4 620 main runs in total~~ → 4 620 runs of the confirmatory arms plus 120 exploratory KG-f1 / KG-f2 runs on NB201/cifar10-valid, 4 740 in total (I-D7, R4 S22; 2026-11-28). (Setup, protocol) | all | EXP/test_v006_pipeline.py::test_W_C5_budget_350_only; test_W_C5_test_seeds_122_181; test_W_C4_ten_target_instances; test_W_C6_main_runs_4620; EXP/test_v006_harness.py::test_W_H7_expanded_main_points_4740 | ✅ |
| C-V40 | The frozen v005 code is unchanged in behaviour (identical syntax trees without docstrings), so the v005 baselines remain valid. (Reproducibility) | — | L1/test_v005_ast_frozen.py::test_W_C8_v005_ast_equals_frozen_commit; EXP/test_v006_harness.py::test_W_H9_no_tracked_file_in_experiments_modified | ✅ |

## Weryfikacja

- 2026-11-27 (Claude): wszystkie 116 testów z kolumny „Test(y)” istnieją (skrypt sprawdzający nazwy funkcji); przebieg w `implementation/experiments/.venv` z `P3NET_NB201_DATA`: `lib` 260 przypadków przeszło, `experiments` 13 przeszło, 0 padło. ~~Wiersze ❌: C-V09, C-V10 (brak testów — do autora testów sesji 1).~~ → C-V09, C-V10: ostrożne brzmienie i status „niesprawdzalne testem w v006” (decyzja autora 2026-11-27: test możliwy, nienapisany; do Limitations).
- 2026-11-28 (Claude, po korekcie D-G4b): `lib/tests/v006/level1` 551 przeszło, `experiments/tests/v006` 63 przeszło, 0 padło; bramka `cards_and_claims_v006` — wynik w następnej linii.
- 2026-11-28 bramka: {'passed': True, 'problems': []}
