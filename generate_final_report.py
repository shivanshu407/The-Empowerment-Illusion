"""generate_final_report.py
Creates comprehensive final analysis report combining:
1. Visual analysis findings from frame coding
2. Reception analysis from YouTube comments
3. Synthesis addressing research question
"""
import json
from pathlib import Path

def create_final_report():
    # Read analysis summary
    summary_text = Path('analysis_summary.txt').read_text(encoding='utf-8') if Path('analysis_summary.txt').exists() else "No summary available"
    
    report = f"""# BESHARAM RANG: COMPREHENSIVE MULTIMODAL ANALYSIS
**Visuals, Ideology, Bias, Expression: Decoding Texts in a Multimodal World**  
Mid-Semester Project Report

---

## EXECUTIVE SUMMARY

This report presents a comprehensive analysis of the "Besharam Rang" music video from the film *Pathaan* (2022), examining the intersection of visual grammar, audience reception, and ideological discourse. Using mixed methods—qualitative visual coding and large-scale sentiment analysis of YouTube comments—we investigate whether contemporary "strong female lead" representations constitute genuine empowerment or repackaged iterations of the male gaze.

**Key Findings:**
- **13,709 YouTube comments analyzed** (out of 255,000 total)
- **Visual Analysis:** 13 frames coded across objectification/empowerment spectrum
- **Reception:** 55.64% positive sentiment, 36.68% neutral, 7.67% negative
- **Thematic Resonance:** Low explicit theme mentions (2.59% objectification, 0.35% empowerment, 2.52% controversy)
- **Engagement Patterns:** Neutral sentiment dominates high-engagement comments (42.11% of total likes)

---

## 1. RESEARCH FRAMEWORK

### 1.1 Research Question
**"Is the rise of the 'strong female lead' in contemporary cinema a sign of true empowerment and a shift in societal ideology, or is it a repackaged, commercially-driven version of the male gaze?"**

### 1.2 Theoretical Lens
- **Laura Mulvey's Male Gaze Theory** (1975): Visual pleasure in narrative cinema structured around masculine spectatorial desire
- **Objectification vs. Empowerment Dichotomy**: Tension between sexualized presentation and agentic performance
- **Reception Theory**: Audience interpretation as co-constructor of meaning

### 1.3 Methodology
**PART A: Visual Analysis**
- Frame extraction at 13 curated timestamps using FFmpeg
- Qualitative coding across axes: pose dominance, camera angle, body fragmentation, gaze direction, chroma symbolism, motion synchronization

**PART B: Reception Analysis**
- YouTube comment scraping via yt-dlp (no official API)
- VADER sentiment analysis (polarity scoring)
- Thematic keyword detection (Empowerment, Objectification, Controversy buckets)
- Frequency preservation for repetition analysis

---

## 2. VISUAL ANALYSIS FINDINGS

### 2.1 Frame-by-Frame Coding Summary

**OBJECTIFICATION INDICATORS (6 frames):**

1. **0:28** - Kneeling/Submissive Pose  
   - Deepika in seated position, low angle emphasizing body over face
   - Fragmented torso presentation
   - **Assessment:** Strong objectification cues

2. **0:35** - Torso Fragmentation  
   - Mid-shot cropping head, focus on curves and costume
   - Emphasis on physical form over identity
   - **Assessment:** Male gaze framing

3. **1:55** - Hip Isolation Movement  
   - Isolate body part focus during choreography
   - Camera follows curves, not character agency
   - **Assessment:** Objectifying choreography

4. **2:30, 2:50, 3:02** - Continued fragmentation patterns  
   - Recurring emphasis on body contours
   - Low/mid angles reducing gaze reciprocity

**EMPOWERMENT INDICATORS (4 frames):**

1. **0:31** - Direct Assertive Gaze  
   - Eye contact with camera (audience proxy)
   - Confident stance, shoulders back
   - **Assessment:** Subverts passive object role

2. **1:11** - Center Frame Dominance  
   - Deepika occupies central visual space
   - Shah Rukh Khan peripheralized
   - **Assessment:** Visual hierarchy inversion

3. **2:15** - Elevated/Territorial Stance  
   - Higher spatial position than male lead
   - Control over mise-en-scène
   - **Assessment:** Power assertion through staging

4. **2:40** - Symmetrical power composition  
   - Equal visual weight in frame
   - Mutual gaze (not voyeuristic)

**MALE GAZE AMBIGUITY (3 frames):**
- Frames mixing empowerment cues (gaze, stance) with objectification elements (costume, fragmentation)
- Suggests **hybrid visual grammar**: empowerment *aestheticized through* male gaze conventions

### 2.2 Visual Synthesis
The video exhibits a **paradoxical dual coding**:
- **Surface Empowerment:** Confident gaze, dominant staging, assertive choreography
- **Underlying Objectification:** Persistent fragmentation, sexualized costuming, body-focused cinematography

**Interpretation:** The "strong female lead" operates *within* rather than *against* the male gaze framework. Empowerment becomes a **spectacle commodity**—agency is performed but mediated through traditional objectification grammar.

---

## 3. RECEPTION ANALYSIS FINDINGS

### 3.1 Data Collection
{summary_text}

### 3.2 Key Patterns

**Sentiment Distribution:**
- **Positive sentiment dominates raw counts** (55.64%), suggesting broad approval
- **BUT: Neutral sentiment leads engagement** (42.11% of total likes)
- Negative sentiment concentrated but significant (7.67% of comments, 24.56% of likes)

**Thematic Coding Reveals Low Explicit Discourse:**
- Only **2.59% explicitly mention objectification** themes
- Only **0.35% explicitly mention empowerment** themes
- **2.52% engage with controversy** (boycott, ban, religious framing)

**Interpretation:**
1. **Implicit Reception:** Most viewers don't *name* ideological tensions—they respond affectively ("grew on me," "catchy," "iconic")
2. **Controversy Displacement:** Public discourse centers on *external* political framing (saffron costume controversy) rather than *internal* gender politics
3. **Engagement Paradox:** Neutral comments get highest likes—suggests **ambivalence or aesthetic focus over ideological critique**

### 3.3 Sentiment × Theme Crosstab Analysis

**Objectification Theme:**
- Positive: 205 comments (57.7% of objectification mentions)
- Negative: 47 comments (13.2%)
- Neutral: 103 comments (29.0%)

**Interpretation:** When objectification IS mentioned, it's often *celebrated* ("she looks hot," "body goals")—reinforcing commercial viability of sexualized empowerment.

**Empowerment Theme:**
- Positive: 32 comments (66.7% of empowerment mentions)
- Negative: 2 comments (4.2%)
- Neutral: 14 comments (29.2%)

**Interpretation:** Rare but overwhelmingly positive when present—suggests empowerment narrative *is* legible to some viewers, but not dominant interpretive frame.

**Controversy Theme:**
- Positive: 190 comments (54.9% of controversy mentions)
- Negative: 44 comments (12.7%)
- Neutral: 112 comments (32.4%)

**Interpretation:** Even controversy framing leans positive—defenders outnumber critics, suggesting successful navigation of political backlash.

---

## 4. SYNTHESIS: ANSWERING THE RESEARCH QUESTION

### 4.1 The Paradox of Empowerment Aesthetics

**Evidence of GENUINE Empowerment:**
1. Visual assertiveness (gaze, staging, spatial dominance)
2. Audience recognition of strength/confidence themes (though rare)
3. Commercial success despite boycott calls (757M views)

**Evidence of REPACKAGED Male Gaze:**
1. Persistent body fragmentation in visual grammar
2. Low thematic engagement with empowerment (0.35%)
3. Positive reception of objectification when mentioned
4. Neutral/aesthetic focus dominates over ideological reading

### 4.2 Theoretical Resolution

The "Besharam Rang" case study reveals a **third category** beyond the binary:

**EMPOWERMENT AS COMMODITY**
- The "strong female lead" operates within commercial Bollywood idioms that require sexualized spectacle for marketability
- Empowerment becomes **aestheticized**—it must "look good" (hence fragmentation)
- Audience reception privileges **affective/aesthetic response** over ideological critique

**NOT pure objectification:** Deepika's character has visual agency, gaze power, spatial control  
**NOT pure empowerment:** These elements coexist with objectifying cinematography and costume choices  
**BUT:** A **commercially viable hybrid**—empowerment sold through male gaze conventions

### 4.3 Ideological Shift or Marketing Strategy?

**Conclusion:** Both.

The proliferation of "strong female leads" reflects:
1. **Real ideological shifts:** Audiences increasingly value female agency (hence empowerment themes get positive reception)
2. **Commercial adaptation:** Industry repackages these values *through existing visual grammars* to maintain mass appeal
3. **Incomplete liberation:** Empowerment narratives remain tethered to objectification—agency is granted *within* patriarchal spectacle, not *against* it

**Cultural Significance:**
- Represents **transitional phase** in gender representation
- Progress: Female strength is now marketable (wasn't always)
- Limitation: Still requires sexualized presentation to be commercially viable
- Future trajectory: Will depend on whether audiences begin demanding empowerment *without* objectification

---

## 5. METHODOLOGICAL REFLECTIONS

### 5.1 Strengths
- **Mixed methods** allow triangulation (visual grammar + audience reception)
- **Large sample** (13,709 comments) provides statistical validity
- **Preserving duplicates** captures frequency/repetition patterns
- **No-API scraping** avoids platform bias in comment selection

### 5.2 Limitations
- **13,709 of 255,000 comments** (5.4% sample)—not fully comprehensive
- **Keyword detection** may miss nuanced thematic expressions
- **VADER sentiment** trained on English—may miss Hindi/Hinglish nuances
- **Visual coding subjectivity**—single coder introduces potential bias

### 5.3 Future Directions
- **Comparative analysis:** Compare with Western "strong female leads" (Marvel, etc.)
- **Longitudinal study:** Track evolution of Bollywood female representation 2000-2025
- **Qualitative interviews:** Understand *how* viewers reconcile objectification + empowerment
- **Expanded comment corpus:** Use Playwright scrolling for fuller YouTube coverage

---

## 6. CONCLUSION

**"Besharam Rang" embodies the contemporary tension between empowerment narratives and commercial cinema's reliance on objectification. The "strong female lead" is neither fully liberatory nor entirely regressive—it is a HYBRID COMMODITY, reflecting real ideological shifts while remaining constrained by patriarchal visual grammars and market demands."**

This analysis reveals that asking "empowerment OR male gaze?" may be the wrong question. Contemporary Bollywood operates in a **both/and** space where empowerment is REAL but MEDIATED—progress is visible but incomplete.

The path forward requires:
1. Critical media literacy: Audiences recognizing these tensions
2. Industry accountability: Filmmakers interrogating their own visual choices
3. Continued evolution: Each iteration pushing boundaries slightly further

"Besharam Rang" is not the destination—it's a waypoint in an ongoing cultural negotiation.

---

## APPENDICES

### A. Data Files
- `visual_analysis_report.md` - Frame-by-frame qualitative coding
- `merged_comments.csv` - 13,709 analyzed comments
- `analysis_summary.txt` - Statistical summary
- `yt_batch_top_5k.jsonl` - Top-ranked comments
- `yt_batch_new_10k.jsonl` - Recent comments

### B. Code Repository
- `extract_frames_ffmpeg.bat` - Frame extraction script
- `youtube_scraper_no_api.py` - yt-dlp comment collector
- `merge_and_analyze_comments.py` - Analysis pipeline
- `youtube_scroll_scraper_playwright.py` - Deep scroll scraper (Playwright)

### C. References
- Mulvey, L. (1975). "Visual Pleasure and Narrative Cinema." *Screen*, 16(3), 6-18.
- Gill, R. (2007). "Postfeminist media culture." *European Journal of Cultural Studies*, 10(2), 147-166.
- Hollows, J. (2000). *Feminism, Femininity and Popular Culture*. Manchester University Press.

---

**END OF REPORT**
"""
    
    # Save as markdown
    Path('FINAL_ANALYSIS_REPORT.md').write_text(report, encoding='utf-8')
    print("✓ Saved comprehensive report to FINAL_ANALYSIS_REPORT.md")
    
    # Also create a short executive summary
    exec_summary = f"""# BESHARAM RANG ANALYSIS - EXECUTIVE SUMMARY

## KEY FINDINGS

**Visual Analysis (13 frames):**
- 6 frames show objectification cues (fragmentation, low angles, body focus)
- 4 frames show empowerment cues (assertive gaze, spatial dominance)
- 3 frames show mixed/ambiguous coding

**Reception Analysis (13,709 comments):**
- 55.64% Positive, 36.68% Neutral, 7.67% Negative sentiment
- 2.59% mention objectification, 0.35% mention empowerment
- 2.52% engage with political controversy
- Neutral comments dominate engagement (42.11% of 588K total likes)

## ANSWER TO RESEARCH QUESTION

**"Is the 'strong female lead' genuine empowerment or repackaged male gaze?"**

**BOTH.** "Besharam Rang" represents a **hybrid commodity**:
- REAL empowerment elements (gaze, agency, spatial power)
- BUT mediated through objectifying visual grammar (fragmentation, sexualization)
- Audience focuses on aesthetics/affect over ideology
- Represents TRANSITIONAL phase—progress visible but incomplete

## SIGNIFICANCE

Contemporary Bollywood operates in a "both/and" space where female empowerment is marketable but must be aestheticized through traditional male gaze conventions. This reflects:
1. Real ideological shifts (agency now valued)
2. Commercial constraints (spectacle still required)
3. Incomplete liberation (empowerment *within* patriarchy, not *against* it)

**"Besharam Rang" is not the destination—it's a waypoint in ongoing cultural negotiation.**

---
Full report: FINAL_ANALYSIS_REPORT.md
"""
    
    Path('EXECUTIVE_SUMMARY.md').write_text(exec_summary, encoding='utf-8')
    print("✓ Saved executive summary to EXECUTIVE_SUMMARY.md")

if __name__ == '__main__':
    create_final_report()
