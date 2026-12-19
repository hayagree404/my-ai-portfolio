# 01: Document Summarization and Research Assistance

**Tool(s) used:** NotebookLM

**AI helped with:** 
Summarization and Research

## Part A: Summaries at three lengths

**Source document:**
chandrayaan3_source_document.pdf

**Source length:** 2 pages

### How I did it 
1. Create a new notebook in NotebookLM and add the source as the only source.
2. Ask in the chat for each length. Keep the instruction to use only the document.
3. Paste each summary below. Count the words.
4. Pick facts from each summary and find them in the source.

### Prompt used
```
Summarise the given source:
- about __ words
- Do not add facts that are not
  in the text
- No technical jargon
```

### Summary 1: about 50 words
Chandrayaan-3 was India's third Moon mission, launched in July 2023. On 23 August 2023, its lander touched down near the lunar south pole. Built with extra fuel and backup systems, the lander and rover explored the surface, measuring soil temperatures and discovering sulphur.

**Actual word count:** 
43

### Summary 2: about 150 words
Chandrayaan-3 was India's third Moon mission, launched in July 2023. Learning from the 2019 Chandrayaan-2 lander crash, engineers built the new lander with extra fuel, stronger legs, and improved backup systems. On 23 August 2023, the Vikram lander successfully touched down near the lunar south pole. This achievement made India the fourth nation to land on the Moon and the first to reach the south pole region. Once deployed, the six-wheeled Pragyan rover travelled across the surface, discovering sulphur and several other elements in the lunar soil. Meanwhile, instruments on the lander recorded ground vibrations, measured soil temperature drops below the surface, and completed a short hop test to guide future sample-return and human missions. After operating for one lunar day, both the lander and rover were put into sleep mode. This historic, low-cost mission significantly elevated India's standing in global space exploration.

**Actual word count:** 
144

### Summary 3: about 300 words
Chandrayaan-3 was India's third Moon exploration mission, conducted by the Indian Space Research Organisation. Launched on 14 July 2023, the spacecraft was designed to achieve a soft landing near the lunar south pole. On 23 August 2023, India became the fourth nation to land on the Moon and the first near the south pole. The landing site was named Shiv Shakti Point, and 23 August was declared National Space Day.
Developed as a follow-up to Chandrayaan-2, which crashed in 2019 due to landing control issues, engineers widened the landing area, strengthened the lander's legs, added extra fuel, and built in backup systems. The spacecraft stack included a propulsion module, the Vikram lander, and the six-wheeled Pragyan rover, costing roughly 615 crore rupees.
After expanding its orbit around Earth, the spacecraft travelled to the Moon, entered lunar orbit, and gradually lowered its height before the lander separated. During the final 20-minute descent, the automated lander slowed down, avoided craters and boulders, and touched down safely.
On the surface, the rover covered about 100 metres over ten days, discovering sulphur, iron, oxygen, and other elements in the soil. The lander measured ground vibrations and found that temperatures drop sharply just below the lunar surface. It also performed a brief hop test by lifting off the ground and landing nearby, testing methods for future sample-return and human missions.
After completing their planned 14 Earth days of operation, the lander and rover were put into sleep mode before lunar night. This historic achievement raised India's standing in space exploration and set the stage for future crewed flights.

**Actual word count:** 
263

### Fact check
| Summary | Fact checked  | In the source? (Y/N) | Correct? (Y/N) | Note |
|---------|------------------------|----------------------|----------------|------|
| 50 | Third Moon mission for India | y | y | The PDF says "third lunar exploration mission" |
| 50 | Launched in July 2023 | y | y | Launched 14 July 2023 |
| 50 | Lander touched down near the south pole on 23 August 2023 | y | y | Touchdown at about 18:04 IST |
| 150 | Extra fuel, stronger legs, backup systems after the 2019 crash | y | y | The PDF also mentions extra sensors |
| 150 | India is the fourth nation to land on the Moon | y | y | The PDF says "soft landing", and the summary drops "soft" |
| 150 | Hop test to guide future sample-return and human missions | y | y | The PDF says the test showed the technology "could be used" for these, which is softer than "guide" |
| 150 | Low cost mission | y | y | About ₹615 crore, described as low compared with similar missions |
| 300 | Fourth nation to land, first near the south pole | y | y | The PDF says "soft landing", which the summary shortens |
| 300 | Hop test for future sample-return and human missions | y | y | The PDF says it showed the technology "could be used" for these missions |
| 300 | After completing their planned 14 Earth days, put into sleep mode | y | n | See below |
| 300 | Set the stage for future crewed flights | y | y | The PDF only says ISRO has planned the Gaganyaan programme |

### Fidelity score (facts correct / facts checked)
| Summary | Correct | Checked | Fidelity |
|---------|---------|---------|----------|
| 50 words | 3 | 3 | 100% |
| 150 words | 4 | 4 | 100% |
| 300 words | 3 | 4 | 75% |

### Observations
-What detail was lost in the shortest summary? 

  India being the fourth country to land, the names Vikram and Pragyan, the cost, and the hop test.

-Did any summary change a number, name or date? 

  No numbers, names or dates changed. The 300-word summary changed a meaning: it said the lander and rover completed their 14 Earth days, but the source says that was the     planned life and they went to sleep earlier.

-The 150-word summary also made two claims slightly stronger than the source: "first to reach the south pole region" (source: first to land so close to it) and the hop test  "to guide" future missions (source: technology "could be used").

-Did the tool follow the word limit? 

  It stayed under each target (43, 143 and 263 words).

-Did NotebookLM's citations help me find the facts quickly?

  Yes
## Part B: Research assistance

**Topic:** 
**Tool(s):** NotebookLM Deep Research / Claude Research / Gemini / other

### Prompt used
```
paste your prompt here
```

### Source check
| # | Point made by the AI | Source named | Link opens? (Y/N) | Source supports the point? (Y/N) |
|---|----------------------|--------------|-------------------|----------------------------------|
| 1 |  |  |  |  |
| 2 |  |  |  |  |
| 3 |  |  |  |  |
| 4 |  |  |  |  |
| 5 |  |  |  |  |

**Real sources:** ___ out of 5

## Screenshots
![NotebookLM summary](screenshots/)

## Result
Fidelity improved with longer summaries? Yes / No / Mixed

## Honest conclusion
(2 to 3 lines: what I trust, what I would verify next time)
