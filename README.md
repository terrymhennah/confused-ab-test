# Confused.com Energy A/B Test Analysis

> Statistical analysis of results page redesign impact on energy switching conversion rates

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://www.python.org/)
[![R](https://img.shields.io/badge/R-4.0+-276DC3.svg)](https://www.r-project.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

## Overview

This project presents a comprehensive A/B test analysis for Confused.com's energy comparison service, evaluating the impact of a results page redesign on customer switching (conversion) rates. The analysis is implemented in **both Python and R**, demonstrating proficiency across data science languages and statistical methodologies.

**Business Context:** Confused.com is a UK price comparison service where customers compare energy suppliers and switch providers. The company earns commission on each successful switch, making conversion rate a critical business metric.

**Test Objective:** Determine whether a new results page design (Variant B) improves the proportion of visitors who complete an energy switch compared to the original design (Variant A).

---

## Key Results

### Primary Outcome

| Metric                      | Variant A (Original) | Variant B (New Design) | Difference     | Statistical Significance |
| --------------------------- | -------------------- | ---------------------- | -------------- | ------------------------ |
| **Conversion Rate**         | 9.57%                | 10.15%                 | **+6.09%**     | ✅ **p = 0.0018**        |
| **Sample Size**             | 50,609               | 50,826                 | -              | -                        |
| **Total Switches**          | 4,841                | 5,158                  | +317           | -                        |
| **95% Confidence Interval** | -                    | -                      | [0.22%, 0.95%] | -                        |

**Conclusion:** The new design demonstrates a **statistically significant 6.09% improvement** in conversion rate (p = 0.0018). With over 50,000 visitors per variant, the test is well-powered and the result is conclusive.

---

## Segmentation Insights

### Performance by Device Type

| Device         | Variant A CR | Variant B CR | Lift        | Insight                          |
| -------------- | ------------ | ------------ | ----------- | -------------------------------- |
| **Mobile** 📱  | 7.07%        | 8.73%        | **+23.47%** | Strong positive impact           |
| **Tablet**     | 9.98%        | 12.39%       | **+24.17%** | Strong positive impact           |
| **Desktop** 🖥️ | 11.82%       | 10.44%       | **-11.66%** | ⚠️ Negative impact - investigate |

**Key Finding:** The new design performs exceptionally well on mobile and tablet devices (+23-24% lift) but shows concerning degradation on desktop (-12%). This suggests a mobile-first design approach that may have compromised desktop usability.

### Performance by Traffic Channel

| Channel            | Variant A CR | Variant B CR | Lift        |
| ------------------ | ------------ | ------------ | ----------- |
| **Email** 📧       | 6.66%        | 7.60%        | **+14.04%** |
| **Paid Search**    | 10.48%       | 11.06%       | **+5.56%**  |
| **Organic Search** | 8.78%        | 9.19%        | **+4.60%**  |

**Key Finding:** Email traffic shows the strongest improvement (+14%), suggesting the new design better serves users with high intent who arrive via marketing campaigns.

---

## Business Recommendations

### Immediate Actions

1. **✅ Deploy new design to mobile and tablet users**
   - Expected impact: +23% conversion uplift on mobile traffic
   - Estimated revenue increase: Significant given mobile's traffic share

2. **⚠️ Investigate desktop performance degradation**
   - Conduct user testing on desktop to identify friction points
   - Consider desktop-specific design optimizations
   - Potentially develop responsive variants optimized per device

3. **📧 Prioritize email channel optimization**
   - Email shows highest lift (+14%) - double down on this channel
   - Test variations in email creative to drive more qualified traffic

### Further Analysis Needed

- User session recordings on desktop to identify usability issues
- Time-on-page and bounce rate analysis by device
- Cost-per-acquisition impact assessment
- Long-term revenue retention by variant (do better converts stay longer?)

---

## Methodology

### Statistical Approach

- **Test Type:** Two-proportion z-test
- **Hypothesis:** H₀: p_A = p_B (no difference) vs H₁: p_A ≠ p_B (difference exists)
- **Significance Level:** α = 0.05
- **Test Period:** March 5-25, 2018 (3 weeks)
- **Randomization:** 50/50 traffic split between variants
- **Power:** High (n > 50,000 per variant)

### Key Assumptions

✅ Random assignment to variants  
✅ Independent observations  
✅ Equal revenue value per switch  
✅ Stable external market conditions during test

---

## Dual Implementation

This analysis is implemented in **both Python and R**, demonstrating language versatility:

### Python Implementation

**Location:** `python/analyze.py`

**Libraries:**

- `pandas` - Data manipulation
- `scipy` - Statistical testing
- `matplotlib` + `seaborn` - Visualization
- `numpy` - Numerical computing

**Strengths:**

- Industry-standard for production ML
- Flexible and extensive ecosystem
- Reproducible analysis pipeline

### R Implementation

**Location:** `r/analyze.R`

**Libraries:**

- `tidyverse` - Data wrangling & visualization
- `lubridate` - Date handling
- Base R `prop.test()` - Statistical testing

**Strengths:**

- Statistical rigor and academic standard
- Elegant visualization with base plotting
- Built-in statistical functions

**Both implementations produce identical results** - demonstrating cross-platform proficiency and reproducible research.

---

## Quick Start

### Python Analysis

```bash
# 1. Clone repository
git clone https://github.com/YOUR-USERNAME/confused-energy-ab-test.git
cd confused-energy-ab-test

# 2. Install dependencies
cd python
pip install pandas numpy matplotlib seaborn scipy

# 3. Run analysis
python analyze.py
```

**Runtime:** ~5 seconds  
**Outputs:** Results printed to console + saved to `../results/`

### R Analysis

```bash
# 1. Navigate to R directory
cd r

# 2. Install packages (one-time)
Rscript -e "install.packages(c('tidyverse', 'lubridate'), repos='http://cran.rstudio.com/')"

# 3. Run analysis
Rscript analyze.R
```

**Runtime:** ~10 seconds  
**Outputs:** Results printed to console + saved to `../results/`

---

## 📁 Project Structure

```
confused-energy-ab-test/
│
├── data/
│   └── ab_test_results.csv        # A/B test dataset (200K+ records) dataset removed
│
├── python/
│   ├── analyze.py                  # Python implementation
│   └── README.md
│
├── r/
│   ├── analyze.R                   # R implementation
│   └── README.md
│
├── results/
│   ├── ab_test_results.png         # Visualization (see below)
│   └── summary.csv                 # Key metrics export
│
├── README.md                       # This file
├── LICENSE                         # MIT License
└── .gitignore
```

---

## Visualisations

### A/B Test Results Comparison

![A/B Test Results](results/ab_test_results.png)

_Left: Conversion rates showing 6.09% lift from Variant B. Right: Equal sample sizes ensuring balanced test._

---

## Analysis Components

Both implementations include:

1. **Data Quality Validation**
   - Missing value checks
   - Data type verification
   - Sample size confirmation

2. **Overall Performance Metrics**
   - Total visits, switches, conversion rate
   - Baseline performance assessment

3. **A/B Test Statistical Analysis**
   - Two-proportion z-test
   - P-value calculation
   - 95% confidence intervals
   - Effect size (lift) measurement

4. **Segmentation Analysis**
   - Device type breakdown (mobile, tablet, desktop)
   - Traffic channel analysis (Paid Search, Email, Organic)
   - Savings potential impact

5. **Professional Visualizations**
   - Conversion rate comparison charts
   - Sample size verification plots
   - Publication-ready graphics

6. **Results Export**
   - Summary statistics CSV
   - High-resolution visualizations
   - Reproducible outputs

---

## Data Dictionary

| Field                | Type        | Description                                                       |
| -------------------- | ----------- | ----------------------------------------------------------------- |
| `date`               | Date        | Visit date (2018-02-05 to 2018-03-25)                             |
| `visitID`            | Integer     | Unique visitor identifier (daily)                                 |
| `deviceType`         | Categorical | Device used: mobile, tablet, or desktop                           |
| `channel`            | Categorical | Traffic source: Paid Search, Email, or Organic Search             |
| `experimentBucket`   | Categorical | Test assignment: None (pre-test), A (original), or B (new design) |
| `maximumSavingsSeen` | Numeric     | Maximum potential annual savings (£) shown to visitor             |
| `switched`           | Binary      | Conversion outcome: 0 = did not switch, 1 = switched              |

**Test Period:** March 5-25, 2018  
**Pre-Test Period:** February 5 - March 4, 2018  
**Total Records:** 200,164  
**Test Period Records:** 101,435

---

## Skills Demonstrated

### Technical

- **Statistical Analysis:** Hypothesis testing, significance testing, confidence intervals
- **A/B Testing:** Experimental design, randomisation, power analysis
- **Programming:** Python (pandas, scipy, matplotlib) and R (tidyverse)
- **Data Visualisation:** Publication-quality charts and plots
- **Segmentation:** Multi-dimensional performance analysis

### Business

- **Conversion Rate Optimization:** E-commerce and digital optimization
- **Revenue Impact Analysis:** Translating statistical findings to business value
- **Stakeholder Communication:** Clear, actionable recommendations
- **Decision Support:** Evidence-based product development guidance

---

## Interesting Findings

### The Mobile-First Paradox

While the new design shows strong overall improvement (+6%), the **device segmentation reveals a critical trade-off:**

- Mobile/Tablet users: +23-24% improvement ✅
- Desktop users: -12% degradation ⚠️

This suggests the design team optimised for mobile-first experience, potentially at the expense of desktop usability. Given the trend toward mobile traffic, this may still be strategically sound, but requires careful monitoring of desktop conversion metrics post-launch.

### Email Traffic Opportunity

Email channel shows the strongest improvement (+14%), suggesting that:

1. Email users arrive with higher intent (already engaged with brand)
2. The new design better serves this high-value segment
3. Additional investment in email marketing could amplify returns

### Statistical Confidence

With p = 0.0018 (well below 0.05 threshold) and tight confidence intervals [0.22%, 0.95%], we can be highly confident this is a real improvement, not random chance. The large sample size (100K+ visitors) provides robust statistical power.

---

## Limitations & Future Work

### Current Limitations

- **Test Duration:** 3-week test may not capture seasonality effects
- **Revenue Data:** Analysis assumes equal value per switch (may not be true)
- **Long-Term Effects:** No data on customer retention or lifetime value
- **External Validity:** Results specific to Confused.com's energy vertical

### Recommended Follow-Up

1. **Extended Testing:** Run test for full quarter to capture seasonality
2. **Revenue Analysis:** Incorporate actual commission values per switch
3. **Retention Study:** Track 6-month retention by variant
4. **Desktop Deep-Dive:** Qualitative research on desktop usability issues
5. **Interaction Effects:** Test device-specific design variants

---

## About

**Terry Manu Hennah** is the founder of **WebIQ Analytics**, a UK marketing measurement consultancy specialising in Marketing Mix Modelling, Analytics Engineering, and CRO. He holds an MSc in Data Science (UWE Bristol, in progress) and serves as Lead Data Analyst & Optimisation Strategist at Inviqa (Havas Group).

- 🌐 Portfolio: [terrymanu.com](https://terrymanu.com)
- 💼 Consultancy: [webiqanalytics.com](https://webiqanalytics.com)
- 📧 Contact: terry.hennah@webiqanalytics.com
- 📅 Book a call: [calendly.com/webiqanalytics/30min](https://calendly.com/webiqanalytics/30min)

---

## License

MIT License - see [LICENSE](LICENSE) file for details.

Copyright (c) 2025 Terry Manu Hennah

---

## Acknowledgments

- **RVU Group / Confused.com** for the interview case study dataset
- **Statistical methodologies:** Kohavi et al. (2020) - "Trustworthy Online Controlled Experiments"

---

_Part of the Data Science Portfolio | Dual-Language Statistical Analysis_
