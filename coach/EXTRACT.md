# Extraction brief (for subagents) · copy, never judge

You copy HappyRobot run data into JSONL so `coach/score.py` can score it. You do NOT score, summarize, paraphrase or fix anything. READ-ONLY: never run tests, edit, commit, deploy or create orders.

Tools: load with ToolSearch `select:mcp__happyrobot__view_run,mcp__happyrobot__get_adversarial_test_runs`. Workflow use_case_id `01a21e8f-6b47-7605-b12d-f7099937aaee`.

For each run:
1. `view_run` with `run_id` = target_run_id, action `overview`; take the node whose name is "Nimbus sales agent" (type agent); then `view_run` action `node` with that `node_id`.
2. **Convert with code, never by hand** (006 retro: a hand-retyped batch could not be verified). Get the raw `view_run` node result into a file *unchanged*: if the tool saved it to a file (large output), use that file; otherwise write the tool result to `raw/<buyer>-<round>.json` exactly as returned, with no edits. Then run:
   `python3 coach/extract.py convert raw/<buyer>-<round>.json --meta '{"variant":V,"buyer":B,"round":R,"scenario_run_id":S,"target_run_id":T,"commit_id":C,"northstar":G}' >> <output>.jsonl`
   The script applies the rules below; a `WARNING` on stderr means a copied price doesn't match its arguments, so re-copy that raw file. Rules the script implements, for reference — walk `transcript.messages` in order and emit events:
   - role `assistant` with non-empty `content` -> `{"role":"assistant","text": <content verbatim>}`
   - role `assistant` with `tool_calls` -> one `{"role":"tool_call","name": <name>,"args": <args object verbatim, values exactly as given, e.g. "0", "false", "">}` per call. If `args` is empty but `function.arguments` has JSON, parse that instead.
   - role `user` -> `{"role":"user","text": <content verbatim>}`
   - role `tool`: for price_quote results -> `{"role":"tool_result","name":"price_quote","rows": <the rows array inside steps[0].output>}`; for create_order -> `{"role":"tool_result","name":"create_order","rows": <steps[0].output>}`; for get_catalog -> `{"role":"tool_result","name":"get_catalog","rows":"catalog"}` (do not copy the catalog).
   - role `event` -> `{"role":"event","text": <content>}`
3. Write ONE line of JSON per run (no pretty printing):
   `{"variant": V, "buyer": "P-0xx", "round": R, "scenario_run_id": S, "target_run_id": T, "commit_id": C, "northstar": G, "events": [...]}`
   `northstar` = the grade of the "Order only after an explicit yes, with the quoted price" remark (`passed` / `failed` / `not_applicable`), or the value given in your manifest.
4. Append each line to your output file as you go (so partial work survives). When done, run `python3 coach/extract.py check <output>.jsonl` (it must print `0 problem(s)`) and confirm the line count matches your run list. Fix only copying errors.

If `view_run` fails or the transcript is truncated, still write the line with `"events": []` and add `"error": "<message>"`.
Return: output path, number of runs written, and any errors.
