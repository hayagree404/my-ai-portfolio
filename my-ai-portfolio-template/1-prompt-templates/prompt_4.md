# Prompt 04: Zero-shot vs Few-shot


**Task:** Classify the customers mail into feedback, query or complaint

## Weak prompt (before)
```
Classify the mails from customer 
```

## Improved prompt (after)
```
ZERO-SHOT
Classify as complaint, query or
feedback: "My order has not arrived."

FEW-SHOT
Classify as complaint, query or
feedback.
"Where is my invoice?" -> query
"Great service, thanks!" -> feedback
"Item arrived broken." -> complaint
"My order has not arrived." ->


```

## Scores (1 to 5)
| Tool | Version | Relevance | Format | Tone | Accuracy |
|------|---------|-----------|--------|------|----------|
| ChatGPT | before |  |  |  |  |
| ChatGPT | after |  |  |  |  |
| Gemini | before |  |  |  |  |
| Gemini | after |  |  |  |  |
| Claude | before |  |  |  |  |
| Claude | after |  |  |  |  |
| Copilot | before |  |  |  |  |
| Copilot | after |  |  |  |  |

## Failure observed

## Change made

## Result after change
Improved / No change / Worse

## Honest conclusion
