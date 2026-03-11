# Confused.com A/B Test Analysis - R Implementation
# Simple, standalone script - just run: Rscript analyze.R

cat("======================================================================\n")
cat("CONFUSED.COM A/B TEST ANALYSIS\n")
cat("======================================================================\n")
cat("\nStarting analysis at", format(Sys.time(), "%Y-%m-%d %H:%M:%S"), "\n\n")

# Load required libraries
suppressPackageStartupMessages({
  library(tidyverse)
  library(lubridate)
})

# ============================================================================
# 1. LOAD DATA
# ============================================================================
cat("1. Loading data...\n")

df <- read_csv("~/webiq-projects/data-science-portfolio/confused-ab-test/data/ab_test_results.csv", show_col_types = FALSE) |>
  select(-1) |>  # Remove index column
  mutate(date = as.Date(date))

cat(sprintf("   ✓ Loaded %s records\n", format(nrow(df), big.mark = ",")))
cat(sprintf("   ✓ Date range: %s to %s\n", min(df$date), max(df$date)))

# ============================================================================
# 2. DATA QUALITY CHECK
# ============================================================================
cat("\n2. Data quality check...\n")

cat(sprintf("   Missing values: %d\n", sum(is.na(df))))
cat(sprintf("   Columns: %s\n", paste(names(df), collapse = ", ")))

# ============================================================================
# 3. OVERALL METRICS
# ============================================================================
cat("\n3. Overall performance...\n")

overall_visits <- nrow(df)
overall_switches <- sum(df$switched)
overall_cr <- mean(df$switched)

cat(sprintf("   Total visits: %s\n", format(overall_visits, big.mark = ",")))
cat(sprintf("   Total switches: %s\n", format(overall_switches, big.mark = ",")))
cat(sprintf("   Overall conversion rate: %.4f (%.2f%%)\n", overall_cr, overall_cr*100))

# ============================================================================
# 4. A/B TEST ANALYSIS
# ============================================================================
cat("\n4. A/B Test analysis...\n")

# Filter test period
test_start <- as.Date("2018-03-05")
test_end <- as.Date("2018-03-25")

df_test <- df |>
  filter(date >= test_start & date <= test_end)

cat(sprintf("   Test period: %s to %s\n", test_start, test_end))
cat(sprintf("   Test visits: %s\n", format(nrow(df_test), big.mark = ",")))

# Filter variants
df_a <- df_test |> filter(experimentBucket == "A")
df_b <- df_test |> filter(experimentBucket == "B")

# Calculate metrics
n_a <- nrow(df_a)
n_b <- nrow(df_b)
x_a <- sum(df_a$switched)
x_b <- sum(df_b$switched)
p_a <- x_a / n_a
p_b <- x_b / n_b

cat(sprintf("\n   VARIANT A (Original):\n"))
cat(sprintf("   - Visits: %s\n", format(n_a, big.mark = ",")))
cat(sprintf("   - Switches: %s\n", format(x_a, big.mark = ",")))
cat(sprintf("   - Conversion rate: %.4f (%.2f%%)\n", p_a, p_a*100))

cat(sprintf("\n   VARIANT B (New Design):\n"))
cat(sprintf("   - Visits: %s\n", format(n_b, big.mark = ",")))
cat(sprintf("   - Switches: %s\n", format(x_b, big.mark = ",")))
cat(sprintf("   - Conversion rate: %.4f (%.2f%%)\n", p_b, p_b*100))

# Calculate lift
lift <- ((p_b - p_a) / p_a) * 100
cat(sprintf("\n   LIFT: %+.2f%%\n", lift))

# ============================================================================
# 5. STATISTICAL SIGNIFICANCE
# ============================================================================
cat("\n5. Statistical significance testing...\n")

# Two-proportion test
prop_test <- prop.test(x = c(x_a, x_b), n = c(n_a, n_b))

cat(sprintf("   Chi-squared: %.4f\n", prop_test$statistic))
cat(sprintf("   P-value: %.4f\n", prop_test$p.value))
cat(sprintf("   95%% CI: [%.2f%%, %.2f%%]\n",
            prop_test$conf.int[1]*100, prop_test$conf.int[2]*100))

if (prop_test$p.value < 0.05) {
  cat("    STATISTICALLY SIGNIFICANT (p < 0.05)\n")
  conclusion <- "SIGNIFICANT"
} else {
  cat("    NOT statistically significant (p >= 0.05)\n")
  conclusion <- "NOT SIGNIFICANT"
}

# ============================================================================
# 6. SEGMENTATION: DEVICE TYPE
# ============================================================================
cat("\n6. Segmentation by device type...\n")

for (device in unique(df_test$deviceType)) {
  df_device <- df_test |> filter(deviceType == device)
  df_device_a <- df_device |> filter(experimentBucket == "A")
  df_device_b <- df_device |> filter(experimentBucket == "B")

  if (nrow(df_device_a) > 0 && nrow(df_device_b) > 0) {
    cr_a <- mean(df_device_a$switched)
    cr_b <- mean(df_device_b$switched)
    device_lift <- ((cr_b - cr_a) / cr_a) * 100

    cat(sprintf("   %s:\n", device))
    cat(sprintf("     A: %.2f%% | B: %.2f%% | Lift: %+.2f%%\n",
                cr_a*100, cr_b*100, device_lift))
  }
}

# ============================================================================
# 7. SEGMENTATION: CHANNEL
# ============================================================================
cat("\n7. Segmentation by channel...\n")

for (channel in unique(df_test$channel)) {
  df_channel <- df_test |> filter(channel == !!channel)
  df_channel_a <- df_channel |> filter(experimentBucket == "A")
  df_channel_b <- df_channel |> filter(experimentBucket == "B")

  if (nrow(df_channel_a) > 0 && nrow(df_channel_b) > 0) {
    cr_a <- mean(df_channel_a$switched)
    cr_b <- mean(df_channel_b$switched)
    channel_lift <- ((cr_b - cr_a) / cr_a) * 100

    cat(sprintf("   %s:\n", channel))
    cat(sprintf("     A: %.2f%% | B: %.2f%% | Lift: %+.2f%%\n",
                cr_a*100, cr_b*100, channel_lift))
  }
}

# ============================================================================
# 8. VISUALISATION
# ============================================================================
cat("\n8. Creating visualizations...\n")

# Create plot
png("../results/ab_test_results.png", width = 1400, height = 500, res = 100)

par(mfrow = c(1, 2))

# Plot 1: Conversion rates
conv_rates <- c(p_a * 100, p_b * 100)
barplot(conv_rates,
        names.arg = c("A (Original)", "B (New Design)"),
        col = c("#3498db", "#e74c3c"),
        main = "A/B Test: Conversion Rate Comparison",
        ylab = "Conversion Rate (%)",
        ylim = c(0, max(conv_rates) * 1.3),
        border = "black")

# Add values on bars
text(x = c(0.7, 1.9), y = conv_rates + 0.1,
     labels = sprintf("%.2f%%", conv_rates),
     font = 2, cex = 1.2)

# Plot 2: Sample sizes
visits <- c(n_a, n_b)
barplot(visits,
        names.arg = c("A (Original)", "B (New Design)"),
        col = c("#3498db", "#e74c3c"),
        main = "Sample Size by Variant",
        ylab = "Number of Visits",
        border = "black")

# Add values on bars
text(x = c(0.7, 1.9), y = visits + max(visits)*0.05,
     labels = format(visits, big.mark = ","),
     font = 2, cex = 1.2)

dev.off()

cat("   ✓ Saved: ../results/ab_test_results.png\n")

# ============================================================================
# 9. EXPORT RESULTS
# ============================================================================
cat("\n9. Exporting results...\n")

# Create summary
summary <- tibble(
  Metric = c(
    "Variant A Conversion Rate",
    "Variant B Conversion Rate",
    "Lift",
    "P-value",
    "Statistical Significance",
    "Sample Size A",
    "Sample Size B"
  ),
  Value = c(
    sprintf("%.2f%%", p_a*100),
    sprintf("%.2f%%", p_b*100),
    sprintf("%+.2f%%", lift),
    sprintf("%.4f", prop_test$p.value),
    conclusion,
    format(n_a, big.mark = ","),
    format(n_b, big.mark = ",")
  )
)

write_csv(summary, "../results/summary.csv")
cat("   ✓ Saved: ../results/summary.csv\n")

# ============================================================================
# 10. FINAL SUMMARY
# ============================================================================
cat("\n======================================================================\n")
cat("FINAL SUMMARY\n")
cat("======================================================================\n")
cat(sprintf("\nVariant A (Original):    %.2f%% conversion\n", p_a*100))
cat(sprintf("Variant B (New Design):  %.2f%% conversion\n", p_b*100))
cat(sprintf("Lift:                    %+.2f%%\n", lift))
cat(sprintf("P-value:                 %.4f\n", prop_test$p.value))
cat(sprintf("Result:                  %s\n", conclusion))
cat(sprintf("\n95%% Confidence Interval: [%.2f%%, %.2f%%]\n",
            prop_test$conf.int[1]*100, prop_test$conf.int[2]*100))
cat(sprintf("Sample Sizes:            A=%s | B=%s\n",
            format(n_a, big.mark = ","), format(n_b, big.mark = ",")))

cat("\n======================================================================\n")
cat("ANALYSIS COMPLETE!\n")
cat("======================================================================\n")
cat("\nCompleted at", format(Sys.time(), "%Y-%m-%d %H:%M:%S"), "\n")
cat("\nResults saved to: ../results/\n")
cat("  - ab_test_results.png\n")
cat("  - summary.csv\n")

