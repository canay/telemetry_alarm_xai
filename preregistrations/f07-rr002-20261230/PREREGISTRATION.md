# Preregistration: when does an anomaly detector's explanation earn a place in the list of channels to inspect?

Published before the main run.

This text states the rules of one experiment on real spacecraft telemetry before any result of its main run exists. The full texts behind it are bound by their SHA-256 values in section 16. If this text and a full text differ, the full text holds, and the difference will be reported.

References in brackets point to the full texts: **P** the full protocol, **M** the evidence-gated channel list, **R** the rival lists, **A** the companion readings, **G** the graph-based readings, and **N** a note on a detector that fails its competence test.

## 1. What was fixed, and when

- The rule of the **evidence-gated channel list** (section 2) was fixed as a rule of its own on December 28, 2026, before the pilot run started and before any channel evidence from this experiment existed.
- The **primary comparison of the experiment** is a different and older one: the detector's own channel evidence against a deviation measure that needs no detector (section 8). The list rule reads the experiment's outputs and changes nothing in it.
- The full protocol was last changed on December 29, 2026, after a pilot run.
- All rules were fixed together on December 30, 2026, before the main run.

The article will be built around the list rule of section 2. This was decided on December 27, 2026, before the pilot run. Which of the questions named here it stresses will be decided after all results are in, and the article will say so. Every comparison named here is reported whatever it shows.

## 2. The evidence-gated channel list

### 2.1 The problem

A detector raises an alarm on a spacecraft with many telemetry channels. Which ones should an engineer inspect first? A simple list, which needs no detector, ranks the channels by how far each has moved from its normal range. The detector also offers its own evidence for each channel. Should it be added?

The rule below admits it only if it makes the list shorter at the same target miss share, and only if the evidence of a different alarm would not shorten the list as much. The second condition guards against a detector that points to the same channels at every alarm.

### 2.2 Definitions

The list, its rivals, and the companion readings (section 8) use Mission1 only. The gate is computed for the primary detector (section 7), which is trained three times. The lists of the other detectors are shown without classes and without a gate.

**Alarm case.** One annotated event that one training of the detector has detected, read at one step t*: among the event's steps with an alarm, the one with the highest total score. The *window* is the 20 steps that end at t*. A case enters if its event was detected with a valid window (section 7) in at least two of the three trainings, and if 23 steps up to t* are valid in all 87 inputs [A 2.5; P 9.1]. All these cases together are the *cohort*. Only 58 of the 87 inputs, the *target channels*, are ranked.

**Cluster.** Events that overlap or lie within 48 hours of each other form one cluster (section 6).

**Miss share** [M 2.4; A 7.1]. For a list of length k, the share of the event's affected channels, as annotated, that are not among the first k. If tied channels straddle position k, each enters with equal probability. The miss share of a cluster is the average over its events, and for each event over its cases.

**Target miss share.** α = 0.10 is primary and α = 0.20 is secondary.

**Two classes of alarms** [M 2.2]. For each case, m is the largest value over the 58 channels of the window average of |x − mean| / (SD + 10⁻⁹), where x is the channel's value and the mean and the SD are those of the normal training data. A case is LOW if m < 3 and HIGH otherwise. If one of the classes then has cases in fewer than 2/α clusters, the limit 3 is replaced by the median of m; LOW and HIGH then mean only the lower and the upper half. If a class still has too few clusters, all cases form one class. The classes are formed once for each α, on the whole cohort, and the rule that was applied is reported.

**Two rankings** [M 2.1]. *Deviation* ranks the channels by the feature deviation of section 7. *Explanation* ranks them by the detector's own evidence. Ties share their average rank.

**Three lists** [M 2.3].

- *Deviation list*: channels in order of the deviation rank.
- *Joint list*: channels in order of the average of the deviation rank and the explanation rank, with equal weights.
- *Placebo list*: like the joint list, but with the explanation of another alarm case, from the same training, the same class, and an event outside this event's cluster. Its miss share is averaged over all such cases.

### 2.3 The gate

For one class with n clusters, let S(k) be the sum over these clusters of the miss share of a list at length k, with the cases of this class only. For each list, two lengths are computed [M 2.5]:

- hi = the smallest k with S(k) + 1 ≤ α(n + 1),
- lo = the smallest k with S(k) ≤ α(n + 1).

If no k qualifies, the length is 58. Here hi assumes that the next cluster is missed completely, lo that it is not missed. All comparisons use exact fractions.

The class then has one of three states [M 2.6]:

| State | Condition | List shown |
|---|---|---|
| OPEN | hi(joint) + 1 ≤ min{lo(deviation), lo(placebo)} | the joint list at length hi(joint) |
| CLOSED | lo(joint) + 1 > min{hi(deviation), hi(placebo)} | the deviation list at length hi(deviation) |
| UNDECIDED | neither | both lists, each at its length hi; the length is the number of channels in at least one of them |

If a case of a class has no partner for the placebo list, the class has no gate and the deviation list is shown. If all cases form one class and that class has fewer than 2/α clusters, there is no list (A 7.8).

### 2.4 Two statements about the shown list

1. If the clusters are exchangeable (their order carries no information), the expected miss share of the shown list for a new cluster of that class is at most α.
2. For any data: if each cluster in turn is left out when hi and lo are computed, with the classes and the pool of placebo partners kept from the whole cohort, then the average miss share over the left-out clusters of the class is at most α. This holds by arithmetic and says nothing about the detector.

Statement 1 also needs classes and a placebo pool that are formed on all clusters, the new one included [M 3]. A real mission does not offer exchangeable clusters: instruments age, and some kinds of event come back. In use, a new cluster is not complete at its first alarm, and t* is found with the annotated times of the event, so false alarms are outside both statements. The level is therefore a target and is never called guaranteed, certified, or controlled.

### 2.5 What is reported

For each class and level: the number of clusters, the class rule that applied, hi and lo of the three lists, the state, and the average length of the shown list [M 4.1].

**Forward test** [M 4.2; A 7.6]. Each cluster is also tested with a rule that is calibrated only on clusters that ended before it began. This needs at least 19 earlier clusters at α = 0.10 and 9 at α = 0.20. Statements 1 and 2 do not cover this test. Its miss share is reported even if it is above the target.

**Two savings, kept apart** [M 4.3]: hi(deviation) minus the average length of the shown list, within each class; and, over all alarms, the length of a deviation list calibrated without classes minus the average length of the shown lists. No sentence about the explanation is based on the second, since it also holds the effect of the classes. Each saving has a band from 1,999 resamples of the clusters. The band is ABOVE if its 5% point is above 0, BELOW if its 95% point is below 0, and NOT SEPARATED otherwise. It is not adjusted for size.

**The sentence for each outcome at α = 0.10 is fixed now** [M 4.5]:

| Outcome in a class | What the article will say |
|---|---|
| OPEN, saving ABOVE | The detector's explanation was admitted. The list had x channels instead of the y that deviation alone needs in the same class, at a target miss share of 10% |
| OPEN, saving not ABOVE | The explanation was admitted. The saving of y − x channels was not separated from zero |
| CLOSED | The explanation was not admitted. The joint list needs z channels, deviation alone y, and the list with another alarm's explanation w |
| UNDECIDED | The events do not decide. Both lists are shown, x channels |
| No gate, too few clusters, or an input withheld | The reason, and no sentence about the explanation |

A closed gate is a result of the method. The rule is also reported in parts: without classes, without the placebo condition, with the joint list always shown, with the deviation list alone where the state is UNDECIDED, and for the first 5, 10, and 20 channels of the deviation ranking [M 4.4].

**Rival lists** [R]. The deviation rank is also joined with three readings that need no detector: raw deviation, deviation given the channel's own recent past, and how often a channel was affected in the training period. A fourth rival uses the explanations of other alarm cases, 20 random draws for each case. These rivals are compared with the joint list at one length for all alarms, without classes and without the gate. The article calls this joint list shorter than all four only if all four bands of the difference (rival minus joint list) are ABOVE. If one band is BELOW, it says which rival was shorter.

**A test on synthetic missions** [M 5]. The rule is also applied to stored outputs of an earlier synthetic experiment of ours: 600 simulated missions with 12 channels and five detectors. Those results were known when the rule was written, so this test can show that the rule works as written, and not that the split into LOW and HIGH is a good choice.

## 3. Question of the experiment, and what is not claimed

For a detector that passes a competence test fixed in advance, does its own evidence rank the annotated affected channels higher than the feature deviation does? Events within the normal range of values and events outside it are kept apart [P 1].

Not claimed, whatever the results: a cause or origin of a fault; a benefit for operators; performance in online use, since the detector's threshold uses later data; a property of all events, since only detected ones are analyzed; and an untouched confirmation (section 4).

## 4. What had been seen before these rules were fixed

- **Mission1's test labels** were opened in September 2026 for an earlier part of the study. Five detectors of our own, run then, detected close to chance. Their own evidence ranked the affected channels above chance, and feature deviation was not worse than it within 0.06 for all five. We knew this when we chose feature deviation as the comparator [P 2].
- **The margin 0.06** (section 8) was chosen in September 2026, before those five detectors were fitted, and **the margin 0.03** in November 2026, after their results. **The 48-hour clusters** and the population to which the intervals refer were chosen in December 2026, after the structure of the labels was known.
- **The levels 0.10 and 0.20 and the minimum of 2/α clusters** were chosen with Mission1's cluster counts in view. We also knew that 58 of the 89 events of section 5 repeat a set of affected channels from the training period. So past events serve as a rival and a memory [A 13].
- **The published detection results** of the primary detector and of SMED were read before these detectors were chosen.
- **The list rule** was written with the results of our synthetic experiment in view: the detector's evidence had been better than deviation for two of six kinds of fault. We had also counted there, by a related measure, how often a faulty channel exceeds 3. The split into LOW and HIGH was designed with that answer in view [M 7].
- **A pilot run on Mission1** took place on December 28 and 29, 2026, with the benchmark's own preprocessing, which uses test labels [P 14]. We saw its running times and its detection values (recall and F0.5) for one training of each detector: seed 42 of Telemanom-ESA, with and without pruning, and seed 123 of DC-VAE-ESA. So two of the three conditions of section 9 had been seen for one seed of each detector. The values lay within bands fixed in advance around the published ones; had the primary detector missed them, the study would have stopped. No threshold, margin, seed, event set, or test was changed because of these values. The pilot's trainings are not used in the main run. The values themselves are not given here. They will be reported with the main results; the SHA-256 of their record is in `hashes/BOUND_FILES.tsv`.
- **No channel ranking** of these detectors on this data exists.

What was changed after the pilot:

| Change | Reason |
|---|---|
| The time limit for Telemanom-ESA's inference was raised from three to five times the published time (section 14) | Running times on invented data and in the pilot. The pilot's detection values were known to those who decided it. If one inference run of the primary detector misses its limit, its competence is not established and section 10 applies, so this change can matter for whether there is a result |
| Three places where our own programs wrote and read a record differently were corrected [P 16.19], and three checks on invented data were moved to the front of the run | Found while checking our code. No training could have started without the correction |
| Storage is planned with the measured quota of 2 TB instead of an assumed 1 TB, with which the run would not have fitted. Faults in the start scripts were corrected | The quota had not been read before. No rule changed |
| The wording of the protocol was corrected, and note N was written | No rule changed. N repeats a decision of December 16 |

## 5. Data and events

- **Data:** ESA Anomaly Detection Benchmark, Zenodo record 15237121. Mission1 has 58 target channels and 87 inputs, and Mission2 has 47 target channels.
- **Split:** Mission1's test period starts on January 1, 2007, and Mission2's on October 1, 2001 [P 4.1].
- **Grid:** values are held forward to a regular grid of 30 seconds (Mission1) or 18 seconds (Mission2).
- **Preprocessing** follows the benchmark's published steps with ten listed differences [P 5.1]. The most important one: the benchmark uses the test labels to put annotated samples back into the grid, and we do not. Test labels are read only when results are evaluated.
- **Events:** all annotated events except communication gaps. An event's *affected channels* are those annotated for it in the test period. Mission1's test period has 91 events. For 89 of them some but not all target channels are affected, and only these can score a ranking.
- **Local and global:** the benchmark calls an event global if a value leaves the range of all normal samples of the whole data set, and local otherwise. Of the 89 events, 48 are local and 41 global [P 4.6].

## 6. Unit of dependence

Events that overlap or lie within 48 hours of each other are joined into one cluster, since neighboring events are not independent [P 1.1]. The 48 hours come from reading the detector's code: an alarm decision of Telemanom-ESA uses inputs over about 45.2 hours on Mission1, if weights below one millionth are left out. One state of the pruning step can reach further; we assume, and say with every interval, that it links no two clusters.

With every event kept, Mission1 has 74 clusters for all 91 events, 75 for the 89 events, 44 for the local and 37 for the global ones. Fewer will remain for the channel comparisons, since only detected events are analyzed. One kind of event makes up 20 of the 48 local events, so each estimate is also shown without each kind, and with 7-day clusters.

## 7. Detectors and channel evidence

| Detector | Role | Training seeds |
|---|---|---|
| Telemanom-ESA with pruning | primary, the only one on which conclusions rest | 42, 1042, 2042 |
| Telemanom-ESA without pruning | descriptive; the same trained models | the same |
| DC-VAE-ESA | descriptive | 123, 1123, 2123 |
| SMED | a separate descriptive part (section 12) | none; it uses no random numbers |

The detectors run in the benchmark's code with eleven listed changes [P 6.4]. The most important one: a line was added to Telemanom-ESA for windows in which the published code stops with an error; nothing is pruned there, and they are counted. The pruning setting is 0.05/7, passed as 0.007142857. Our pruned version does not reproduce the unknown procedure behind the published value of 0.061 (section 9). DC-VAE-ESA uses a fixed threshold of five standard deviations. A seed is never replaced [P 6.1].

**When the evidence is read.** An event is detected if the detector raises an alarm on any target channel at one of the event's steps. The total score is summed over the 58 channels, and a tie for t* goes to the earliest step. The window (10 minutes on Mission1) has to lie in the test period and hold an observed value for every target channel. Otherwise the case is dropped for every source and counted [P 7.1].

**Sources** [P 7.2]:

- **The detector's own evidence.** For Telemanom-ESA, the smoothed absolute forecast error of the channel at t*, divided by the SD that the detector stored for the channel (the range for two-valued channels). For DC-VAE-ESA, |x − predicted mean| / predicted SD at t*. For SMED, the channel's score divided by its threshold.
- **Feature deviation, the comparator.** Four features of the window are computed for each channel: mean, SD, slope, and last minus first value. Each is standardized by its mean and SD over normal training windows, and the four absolute values are added.
- **Raw deviation** (secondary): the window average of |x − mean| / (SD + 10⁻⁹).
- **Occlusion** (secondary): the drop of the detector's total score at t* when one channel's input history is replaced by the channel's stored center.

## 8. The six comparisons

For each event, a source is scored by the AUROC of its channel ranking against the affected channels: the share of pairs of one affected and one unaffected channel that are ordered correctly, with ties counted as one half [P 8]. The difference d is the AUROC of the detector's own evidence minus the AUROC of the feature deviation, averaged over the seeds that detected the event. An event is analyzed if it was detected with a valid window in at least two of the three trainings. The estimate is the average of d over these events, each with weight one [P 9.1]. The list and the companion readings also need the 23 valid steps of section 2.2 and can have fewer events.

| No. | Mission and events | Direction of interest | Reference margin |
|---|---|---|---|
| 1 | Mission1, local | own evidence better by more than | 0.03 |
| 2 | Mission1, local | an advantage of that size excluded | 0.03 |
| 3 | Mission1, global | feature deviation not worse by | 0.06 |
| 4 | Mission1, all | feature deviation not worse by | 0.06 |
| 5 | Mission2, global | as 3 | 0.06 |
| 6 | Mission2, all | as 4 | 0.06 |

**These comparisons are descriptive** [P 9.3]. In our synthetic studies no test held its level closely enough for six tests at these cluster counts. So there is no p-value at a margin, no error rate, and no word such as "supported", "excluded", or "non-inferior". For each comparison the article gives the estimate with its sign, the 90% and 95% intervals, the margin as a printed constant, the numbers of events and clusters, and the largest kind of event with its share. It draws no conclusion from where an interval lies relative to a margin or to zero.

**Intervals** [P 9.2]. Two procedures are computed on the clusters, and the wider end of the two is used on each side: a cluster-robust t interval (CR2 variance, Bell–McCaffrey degrees of freedom) and a bootstrap-t interval from 3,999 resamples of the clusters. The nominal level is made stricter by a value that is calibrated by simulation for the realized cluster sizes. If the simulation gives no such value, the t interval at the nominal level is printed and marked as not adjusted. The *calibrated test* uses the same two procedures, and both have to reject at the stricter level. An interval is printed only if there are at least two clusters, at least ten effective clusters (N²/Σn², with n the cluster sizes), and some variation between clusters. Otherwise the estimate is printed with its range when each cluster is left out in turn.

**Conditions for reading a comparison.** At least 30 events have to be analyzed in the group. The detector's own evidence, and for comparison 2 the feature deviation too, has to rank affected channels better than chance by the same calibrated test at one-sided 0.05 [P 9.4]. If a condition fails, the estimate is reported with that remark. A failed condition is not evidence of no effect.

**Second table: the companion readings** [A; G]. Six further contrasts are named in advance on the primary detector's cases, also without tests: (a) the detector's evidence against a memory of past annotated events; (b) the length saved by the joint list without classes; (c) deviation given the parents of a channel in a graph learned from normal data, against plain deviation, in ranking the channels annotated first above the later ones, at the first alarm; (d) forecast errors of a general forecasting model, Chronos-2, against the detector's evidence, reported as a contrast only if Chronos-2 beats a last-value forecast on normal data; (e) the parent-based deviation against one that uses as many inputs not linked to the channel; (f) the detector's evidence against the error of a linear prediction from the recent past of all inputs. Contrasts (c), (e), and (f) are also computed on all affected channels.

Unlike the six comparisons, these contrasts are worded by direction: higher or lower if the 90% interval (for (b), the band of section 2.5) lies on one side of zero, and "not separated" otherwise. The sentences are fixed [A 15; G 7]. This is a rule of display and not a test. The graph is a working model and is never called the spacecraft's causal structure.

## 9. The competence test

Each training is tested on Mission1's test period, before any channel ranking exists [P 6.2, 6.3]:

1. **Recall:** at least 0.50 of the events, by the benchmark's own metric code.
2. **Corrected event-wise F0.5:** at least 0.05, by the same code. *Corrected* means that precision is multiplied by one minus the share of normal time under alarm. The limit is low on purpose: the published value for this detector is 0.061. The burden of false alarms is printed beside every result.
3. **Better than the same alarms at other times:** the alarm history is shifted in time 1,000 times within each calendar year. For each event, the score is 1 if the event is hit, minus the share of shifted histories that hit it. The average over all 91 events has to exceed 0.10 by the calibrated test of section 8. The calibrated level for Mission1's 74 clusters is 0.03. It was computed from the cluster sizes alone, before the pilot.

The detector is *competent* only if all three trainings meet all three conditions. It is *not competent* if any condition is measured and missed. If nothing is missed but a training did not finish, or a condition could not be computed, its *competence is not established*. The third condition describes this test period and is no certified error rate.

## 10. If the primary detector does not pass

If the primary detector is not competent, or its competence is not established, then

- no conclusion about a detector or an explanation is drawn from the real data;
- the channel values of Mission1 are printed where they are valid and confirmed by the second program (section 11), under the heading that the detector did not pass, or that its competence was not established;
- the same holds for the evidence-gated list and the companion readings on this data [N];
- Mission2 is not opened;
- the evidence for the method then rests on the synthetic missions.

The same consequences follow if a check of section 11 fails, if Mission1 stops, or if a total limit is reached. Then no channel values are printed either.

If the detector passes but fewer than 30 events remain in a group, or the intervals cannot be computed, the article says that the data did not carry enough information, and not that there is no difference.

## 11. Checks

- **Identity check.** A score that is identical by construction is sent through both code paths. The AUROCs have to agree on every event to 10⁻¹² [P 10].
- **Random labels.** The affected channels of each event are replaced 2,000 times by random channels of the same number. The mean AUROC of each source has to be 0.5 within four Monte Carlo standard errors.
- **Label leakage.** Preprocessing of the whole test part and inference on its first 30 days are repeated with invented label files. Outputs that should not depend on labels must not change [P 5.2]. This does not prove that no label can reach a detector.
- **Use of later data.** On those 30 days and on invented data, preprocessing is repeated with changed values after a cut. Values before the cut must not change.
- **Second program.** Every reported value is computed again, from the stored scores and alarms, by a second program that shares no analysis code with the first. It does not repeat the detectors' runs, the occlusion runs, or the calibration by simulation. A value on which the two disagree, or that was not computed twice, is withheld and listed [P 3.3, 13].

If the identity check or the random-label check fails, or the second program does not confirm it, no channel result of that mission is reported. The check itself is.

## 12. The SMED part

SMED (Brancato et al. 2026, doi 10.1016/j.ast.2026.113957) scores each channel against its own recent past. Its published detection results on Mission1 are far better than those of the primary detector. It runs once, on Mission1 only, with its authors' public code and fixed settings (750 reference samples, 100 query samples, a decision every 5 samples) [P 6.5].

Its channel evidence is analyzed only if our run reproduces the published detection: F0.5 between 0.892 and 0.912, precision between 0.972 and 0.992, and recall within 0.681 ± (1/N + 0.0005), where N is the number of events. It also has to meet the three conditions of section 9. If not, only these detection values are reported, and no setting is changed. SMED's results are never pooled with the primary detector's.

## 13. Mission2

Mission2 has not been opened: only its size, checksums, and list of files are known, together with what others have published about it. It is opened only if all six conditions hold [P 4.5]:

1. The author has chosen to use Mission2. This was decided before the pilot.
2. The rules are fixed.
3. The primary detector is competent on Mission1.
4. Mission1's analysis ran to its end, and none of its checks failed.
5. Mission1 gave at least one analyzed event, for its checks.
6. The second program confirms Mission1's decisions.

If a condition fails, Mission2 stays closed and the reason is reported. If anyone reads its content earlier, it is not used in this experiment; a named person attests the register of such access before Mission1's results are released. Technical facts that only the closed archive holds, such as the names of inputs, are added by rules that are already fixed. On Mission2 the detector has to pass the same three conditions again. If it does not, no channel result of Mission2 is computed, and Mission1's results stand. Mission2 needs another computer. If none has passed its test on invented data in time, the author decides about Mission2 before Mission1's results are released. The two missions' results are printed side by side, never pooled, and no replication is claimed.

## 14. Time limits and stops

| Step | Limit |
|---|---|
| Telemanom-ESA, one training | 25.4 h (Mission1), 10.3 h (Mission2) |
| Telemanom-ESA, one inference run | 36,355 s = 10.1 h (Mission1), 55,390 s = 15.4 h (Mission2) |
| DC-VAE-ESA, one training | 15.2 h (Mission1), 3.9 h (Mission2) |
| DC-VAE-ESA, one inference run | 5.0 h (Mission1), 6.6 h (Mission2) |
| SMED | 1.3 h |
| Occlusion, per detector and seed | 4 h |
| Evaluation, per mission | 24 h |
| Second program, per mission | 12 h |
| Whole experiment | 200 GPU hours and 21 days, without waiting in the queue of TRUBA, the computing center on which Mission1 runs |

Except for Telemanom-ESA's inference, the limits of published steps are three times the published time [P 13, with the other limits]. A training or inference run that misses its limit counts as not finished. A run that is cut off from outside is resumed at most twice.

The whole experiment stops if labels are found to leak into the detectors, if the data are invalid, if a license or ethics problem arises, or if a total limit is reached. If preprocessing, a check of the pipeline, or the evaluation fails or misses its limit, that mission stops there, and what that stage had computed is not reported as a result [P 12].

After any output of the main run, no seed, threshold, margin, window, event set, unit, or test is changed. No exploratory result may replace a missing primary one. A stopped mission, or a fault found in the analysis program after results exist, can be taken up again only by a dated amendment that names what had been seen. The article reports each one, and none has the standing of a rule fixed in advance. If a fault in the second program is repaired, both comparisons are kept.

## 15. Random numbers

All draws of the analysis use NumPy's PCG64 generator with `SeedSequence(root, spawn_key=key)` [P 9.5; A 12.6]. The number below is the first element of the key. A draw is made once.

| Root | Used for | Draws |
|---|---|---|
| 20261124 | intervals and tests, key 9 | 3,999 cluster resamples |
| 20261124 | random labels, key 7 | 2,000 per group of events |
| 20261124 | event bootstrap (shown only), key 8 | 19,999 |
| 20261124 | invented labels and changed values, keys 5 and 6 | see P 9.5 |
| 20261125 | calibration by simulation | 20,000 per setting |
| 20261218 | bands of list lengths, key 3 | 1,999 cluster resamples |
| 20261218 | partners of the fourth rival list, key 2 | 20 per case |
| 20261218 | draws of synthetic missions, key 6 | 200 per setting |
| 20261218 | companion readings, keys 1, 4, 5, and 9 | as specified in A 12.6 |
| 20261217 | graph readings | as specified in G 9 |

## 16. Deviations from our own rules, and the bound texts

Before the main run, 31 deviations from our own rules were on record. None changes a threshold, an event set, or a test of the comparisons in section 8. These 23 concern the computation, the data, or what had been seen (items 8 and 9 hold three each):

1. The raw text of SMED's code was to stay unread. On December 25 parts were displayed during a search for a loading error. No result and no event was seen, and our use of SMED had been fixed before.
2. ESA's files were to stay closed to those who prepare the run. On December 24 the header and one row of Mission1's published channel list were displayed. No value and no label was seen.
3. Two checks of the SMED part use a tolerance of 10⁻⁵ instead of 10⁻⁹ or exact equality, because SMED stores its values in single precision. The tolerance was chosen after differences on invented data had been seen.
4. The occlusion runs on processors, but its time is counted as GPU time.
5. In one check, both routes use our own copy of the detector's network. A separate comparison with the original framework covers this.
6. SMED's code puts a sample that lies exactly on the split date into both parts. All later windows of that channel move by one sample, and its decisions can change. We will report how many channels have one.
7. SMED's ratio of score to threshold is formed in memory, and not written, before its reproduction is checked.
8. Three small points in the SMED part: in about one channel of five, a leakage check compares one decision fewer; four marks on how a score was carried to the grid are kept as counts only; and the stored output is opened to check its hash even if its results are not accepted.
9. In three rare cases (a required file is missing or changed; occlusion runs are dropped by plan; a list of input names for Mission2 is faulty), the program records another reason than our list of expected test outcomes, or records it at another step. No value is released by this.
10. The calibration in the main run uses Python 3.9.0 and NumPy 1.21.6 instead of 3.12.7 and 2.3.5. An earlier calibration gave the same result.
11. The calibration that gave the level 0.03 ran under Python 3.12.12 and NumPy 2.5.2, and gave the same result in the main run's environment.
12. On invented data, repeated trainings of DC-VAE-ESA on the GPU gave slightly different weights. Outputs differed by at most 2.6 × 10⁻⁶, and the alarms were the same.
13. The time to the first GPU training step was measured instead of the compile time.
14. SMED's code imports a module that we keep closed. Two empty modules stand in its place. If the run needs them, the SMED part fails and closes.
15. One of our checks before the pilot expected a wrong form of an empty value and was corrected after it had said "not passed". No result of the pilot had been seen.
16. Storage is planned with the measured quota (section 4).
17. On December 26 the side that writes the first analysis program saw 60 lines of a test helper of the second one, without a rule or a value. Nothing was used.
18. The list of files that the main run must not read was to hold every file in the pilot's folder. We took out 1,636 files of the benchmark's public code, 163 of them in compiled form, and three parameter files, because the main run writes the same parameter files itself and would have refused them. Everything the pilot produced stays on the list.
19. Before the rules were fixed, two short jobs read Mission1's files. One compared the training means and SDs of the pilot with those formed by our own code, for the training period alone, and read the 87 published input files with our own reader. The other ran our input check on the same files. They printed counts and the size of two differences, and no data value.

The other eight concern internal work, such as the form of records or a private backup copy.

The full texts and the code will be opened with the article, without names of computers, accounts, and internal roles. A file changed in this way is published with the SHA-256 of its original.

| Text or file | SHA-256 |
|---|---|
| **P**: Full protocol, version 3.25 | `795a7ecfa70e20a53c971654dedcc975314ed9a345eef8d69fb0e1a01783074f` |
| **M**: Evidence-gated channel list | `a05077d41e745243835738a3f18d1447dabed7bc7f49a4ee25f1c36ec7156585` |
| **R**: Rival lists | `8e6ede080648d709ade7c15dd602bc9a61c8f88e4f745fcb593c74e48008c44d` |
| **A**: Companion readings | `94e01c4d5a7c0d2f51e6505917bdbe8384cd75f769924bb38016390f2f303f96` |
| **G**: Graph-based readings | `787e49f9a0543456ebe7423b0ba8ccdaecdc4a55261a3e60e7a44c4be5d71e6b` |
| **N**: Note on a detector that fails its competence test | `867dca8fc5190953da2a804c9823dcb78842c13d6668b718696f6f2e71e3dbbc` |
| Full list of the 31 deviations | `c2c7a12b7f861f6747df4d0c8b2467c43b9c8a58ceb3fa0c5ddf8c112d15ae6c` |
| List of all 1,029 program and test files | `602ea2e20a94dacc55bcb39b15c624208506dc3d7c067bb896eede35bf0cfebf` |

