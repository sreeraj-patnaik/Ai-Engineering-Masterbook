# Practice challenges and worked answers

Try each change in a local copy. Keep the original fixture so the next comparison stays fair.

| Unit | Try it | How to check your answer |
|---|---|---|
| 01 | Change the latency threshold to 21 with a strict greater-than comparison. | The slow list contains 24 and 97. The mean remains 40. |
| 02 | Double a document vector. | Its dot product doubles. Its cosine stays constant for a nonzero vector and query. |
| 03 | Change the false-negative cost to ten and false-positive cost to one. | One of each costs eleven. Four false positives and no misses costs four. Choose a threshold on validation data. |
| 03 | Remove the hidden activation in both XOR networks. | Two affine operations collapse to one affine map. It cannot perfectly separate opposite corners. |
| 04 | Replace fees with fee in the query. | The word model now has a known unigram. Check the feature count before trusting the label. |
| 05 | Replace the causal mask with all True in a scratch copy. | The future-token invariance check should fail. Restore the mask before training. |
| 06 | Give the validator a well-formed but incorrect weekday. | It passes the schema. Compare the returned answer with the original notice to catch the error. |
| 07 | Increase rank to two and adjust both factors. | The factors now contain 2 times (6 plus 4) = 20 entries. The base still contains 24. |
| 08 | Reverse the order of tied documents. | A stable sort preserves the new order within a tie. Define a secondary rule when order matters. |
| 09 | Ask for a fee refund deadline. | F1 alone is insufficient. The controlled vocabulary rejects the extra intent. |
| 10 | Add blank and unsupported requests to the parity loop. | The direct and runnable paths must return identical abstentions. |
| 11 | Set the scripted policy budget to one. | One lookup succeeds, then the budget expires before finish. |
| 12 | Reject the second draft. | Its local status becomes rejected. There must be no external effect. |
| 13 | Map the exact tuition question to fee deadline before ranking and answering. | The original positives should reach five of five. Reserve new questions before deciding this generalized. |
| 14 | Try West as a student in a local test. | The permitted fee source is F2. East-only items must not leak. |
| 15 | Add a role field to the request. | Expect 422 from schema validation. A legitimate unsupported question still returns 200. |
| 16 | Hold out an entire pattern rather than a noise draw. | Retrain and report error on the unseen pattern separately. No fixed score is promised. |

The capstone is in the PDF. Preserve the original evaluation results and record every modification to prompts, fixtures, retrieval rules and model versions.
