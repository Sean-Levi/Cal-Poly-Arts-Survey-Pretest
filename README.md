# Cal Poly Arts survey pretest

This repository contains a draft survey and a ChatGPT pretest for the Cal Poly Arts proposal. The study asks whether attending a live performance affects student well-being and social connectedness. The pretest checks whether students can understand the ticket instructions and answer the attendance questions.

| File | Use |
|---|---|
| [survey-draft.md](survey-draft.md) | Shared measures, invitation, ticket messages, and attendance question |
| [student-waitlist.md](student-waitlist.md) | Study details for the individual waitlist RCT |
| [partner-design-template.md](partner-design-template.md) | Fill in the second design when its details are agreed |
| [pretest-prompt.md](pretest-prompt.md) | Reusable prompt and fictional respondent scenarios |
| [pretest-log.md](pretest-log.md) | Initial walkthrough and a place to document later runs |
| [run_pretest.py](run_pretest.py) | EDSL example for the attendance question and ticket instructions |
| [requirements.txt](requirements.txt) | Python dependency for the EDSL example |

## Run the EDSL example

Open PowerShell in the folder containing these files. Preview the four fictional cases first:

```powershell
py run_pretest.py
```

To run those cases through a model, install EDSL and start the live run:

```powershell
py -m pip install -r requirements.txt
py run_pretest.py --live
```

On macOS or Linux, use `python3` in place of `py`. The live run uses your existing `EXPECTED_PARROT_API_KEY` or asks for it in the terminal without displaying it. Get a key from [Expected Parrot](https://www.expectedparrot.com/). The model answers three questions for each of four fictional students. The provider may charge for model calls. The default model is `gpt-4o-mini`. Use `--model MODEL_NAME` to choose a different model available to your account.

The script saves a dated CSV with the model name, case ID, attendance response, interpretation of ticket timing, and clarity feedback. Compare the answers to the expected paths printed by the preview and log any wording fixes. This example tests the study-written materials. The [draft survey](survey-draft.md) links to the published WHO-5 and UCLA items for a separate pretest if you include their exact wording.

## Run the same workflow in ChatGPT

1. Open a new ChatGPT chat. Attach `survey-draft.md` and the design file you want to test.
2. Paste the prompt and one fictional scenario from `pretest-prompt.md`. Use sample event names and dates that match the design. Start a new chat for each scenario.
3. Record which question or instruction gave the respondent trouble, the wording change, and the outcome of the retest in `pretest-log.md`. Record the model and run date when available.
4. To test the published items themselves, provide the exact WHO-5 and three-item UCLA text and response options from the linked instruments. The draft links to those items and contains the full wording for the project-specific messages and attendance question.

## Reusing the setup for the second design

Reuse the study motivation, WHO-5 and UCLA measures, scoring rules, attendance question format, pretest prompt, and review log. Fill in the second design's assignment unit, comparison group, ticket instructions, survey dates, and attendance procedure in `partner-design-template.md`. Adapt the fictional scenarios to those details. The second design's analysis, power, and budget depend on its own assignment and ticket plan.

## Research references

- Horton, Filippas, and Manning. [*Large Language Models as Simulated Economic Agents: What Can We Learn from Homo Silicus?*](https://www.nber.org/papers/w31122). The use of fictional decision-makers with specified circumstances informs the pretest.
- Dominguez-Olmedo, Hardt, and Mendler-Dünner. [*Questioning the Survey Responses of Large Language Models*](https://arxiv.org/abs/2306.07951). The team's simulated responses serve as questionnaire feedback. The study's turnout and outcome estimates would come from real students.
