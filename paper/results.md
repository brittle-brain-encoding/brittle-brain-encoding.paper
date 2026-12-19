---
kernelspec:
  name: python3
  display_name: 'Python 3'
---

# Results

% Imported from "PPO paper.docx" (2026-12-18). The prose is the authors'.
% Every result number and every figure is a PENDING marker: the hub never types a
% result by hand, and the `encoding` component does not commit these tables and
% figures yet. Each marker has a `% TODO(encoding)` comment; the draft value is in
% the Word document. Replace each marker with an {eval} on RESULTS, and each
% figure placeholder with :::{figure} data/encoding/..., once the component
% commits them.

```{code-cell} python3
:tags: [remove-cell]
import sys
from pathlib import Path

root = next(p for p in (Path.cwd(), *Path.cwd().parents) if (p / "myst.yml").is_file())
sys.path.insert(0, str(root / "paper"))
from _results import RESULTS
```


## Aim 1: ranking models through brain encoding performance

% TODO(author): "1095 brain parcels" here, "1097 parcels" in Methods (MIST). Which is right?
Our first aim was to rank models in terms of brain encoding performance, after completing training on within-distribution data. A separate brain encoding model was trained for each layer, across four layers (conv2, conv3, conv4, linear), using 1095 brain parcels as targets.

% TODO(encoding): Figure 2, committed by the component or redrawn here from tidy tables
% (R² per model/subject/layer/parcel/ROI).
:::{note} Figure 2 — pending (to be committed by the `encoding` component)
Comparison of the brain encoding R² scores of the different models. **a** Brain encoding R2 scores, averaged over brain parcels. Each dot corresponds to the value for a layer and a subject (the ResNet being evaluated on just one layer, it presents less sample points). **b** Mean brain encoding R² score per layer for each model. Each plot represents the scores averaged of the whole brain (top left) or different ROIs of the visual cortex. **c** Brain encoding maps per model. The maps represent the brain encoding R² score per parcel, averaged over subjects, for each model's conv3 layer (except for the ResNet). For each model we see a similar spatial distribution of the R² score. The regions that get the highest R² scores are located in the visual cortex, the dorsal attentional path and in the motor cortex. **d** Brain encoding maps per subject. The maps represent the brain encoding R² score averaged over models, for the conv3 layer (except for the ResNet). The maps of the different subjects show more noticeable differences in R² amplitude than the maps per model, but the overall spatial distributions remain very similar. The regions that get the highest R² scores are located in the visual cortex, the dorsal attentional path and in the motor cortex.
:::

% TODO(encoding): Table 1 is an image in the draft; the component should commit the
% table of pairwise R² differences and test results, rendered here from RESULTS.
:::{note} Table 1 — pending (to be committed by the `encoding` component)
Difference of brain encoding R² between models for each subject and layer. The R² scores are averaged across brain parcels and across sequences of 100 TRs. The asterisks denote significance of a two sided Wilcoxon signed-rank test. One, two or three asterisks correspond respectively to a p-value < 0.05, a p-value FDR corrected (Benjamini/Yekutieli) < 0.05 and a p-value Bonferroni corrected < 0.05.
:::

% TODO(encoding): magnitude of the R² differences between objectives (draft: "less than ... percent").
The PPO model achieved the highest overall brain encoding R², on average across subjects and model layer, see **Figure 2a**. The second-best model was the Imitation model, followed by the ResNet proxy model, and then the Untrained model. This ranking was statistically significant across nearly all layers and subjects (p<0.05, paired Wilcoxon two-sided test, Bonferroni-corrected; see **Table 1**). Yet, the differences in brain encoding accuracy across different learning objectives only had a limited magnitude, less than **[pending]** of R².

% TODO(encoding): R² of the model trained on permuted input (draft gives an upper bound).
Interestingly, the brain encoding performance of the ResNet model was not significantly different from that of the Untrained model. The R² scores of the Untrained model were well above chance: a model trained on permuted input data has an R² very close to 0 (**[pending]**, results not shown). This indicated that even random projections of pixel-level data may be sufficient to encode brain activity in this video game task.

Overall, brain encoding allowed for a statistically significant ranking of model training objectives, though performance differences among the top models remained small.

## Aim 2: probing parallel hierarchies of representations between models and the brain

### The conv3 layer has the highest brain encoding score, for trained models

% TODO(encoding): largest R² difference across layers.
We next compared the brain encoding accuracy between layers, for all the models sharing the same architecture. For each type of trained model (PPO, imitation and Resnet proxy), the 3rd convolutional layer of the models was the one producing the highest brain encoding accuracy, on average over subjects and brain parcels. The difference of R² across layers remained small in amplitude - less than **[pending]**. This pattern remains consistent when averaging the R² scores on specific brain regions, notably in the visual cortex (see **Figure 2b**). By contrast, for the Untrained model, the accuracy of the conv3 layer was almost the same as conv2, and accuracy dropped sharply for subsequent levels after that.

Overall, the 3rd convolutional layer emerged as an optimal target for brain encoding and, for the following results, unless mentioned otherwise, the presented R² scores will correspond to this layer.

### All the models (and layers) produced brain encoding maps with similar topography

% TODO(encoding): spatial correlations of maps between models (mean, range),
% between subjects (mean, range) and between layers (mean, range).
Next, we examined whether different models encoded distinct brain regions. Within subjects, brain encoding maps were highly consistent across models, with an average Pearson's spatial correlation coefficient of **[pending]** (range: **[pending]**) across model pairs. This was evident in **Figure 2c**, which showed strikingly similar brain encoding maps for each model, averaged across subjects.

Across subjects, brain encoding maps for a given model were also similar but showed greater variability, with an average Pearson's correlation coefficient of **[pending]** (range: **[pending]**). This substantial individual variance is illustrated in **Figure 2d**, presenting each subject's brain encoding maps, averaged across models.

The maps were also very consistent across layers, see [Supplementary Material II](supplementary.md). The average Pearson's correlation coefficient between two maps of the same subject and model but different layers was **[pending]** (with values ranging from **[pending]** to **[pending]**).

The regions where the models could explain the highest proportion of the brain activity signal were the visual and the dorsal attentional networks, as defined by the Yeo-Krienen 7 resting-state network parcellation. Moreover, more variance was explained in the primary visual cortex (V1, V2 and V3) than in more specialized areas of the secondary visual cortex (FFA and PPA), see [Supplementary Material III](supplementary.md).

Overall, we found that the brain encoding maps were extremely consistent across models, capturing mostly visual and dorsal attentional cortices with substantial inter-subject variance.

## Aim 3: Relationship between task performance and brain encoding accuracy

We next examined whether model performance on the task (game score or imitation) was associated with its ability to encode individual brain activity.

% TODO(encoding): Figure 3.
:::{note} Figure 3 — pending (to be committed by the `encoding` component)
Training effects on brain encoding and task performance. **a**: Brain encoding R² for each model and subject across training checkpoints (averaged over brain parcels, evaluated on the test set). **b**: Difference maps showing changes in R² between early training (10--15%) and the final checkpoint, averaged across subjects. **c**: Correlation between brain encoding and game score for the PPO model across checkpoints. Dashed lines show linear fits. **d**: Correlation between brain encoding and imitation score for the Imitation models across checkpoints. Dashed lines show linear fits.
:::

### Robust association between task performance and brain encoding across training stages

We first tested this relationship across different stages of training, as models gradually improved at the task. Model checkpoints saved at different stages revealed a steady increase in brain encoding accuracy (**Figure 3a**), with the exception of the ResNet proxy model, which showed little improvement. Gains were concentrated in the same regions that already showed strong encoding (**Figure 3b**).

% TODO(encoding): per-subject correlation between imitation score and brain encoding
% across checkpoints (draft gives a lower bound on Pearson's r).
We quantified PPO performance as the average distance travelled per level (**Figure 3c**). Although distinct from the RL reward signal, this measure similarly reflects the model's ability to progress through the game. For all subjects, PPO brain encoding accuracy correlated strongly with this performance across training checkpoints. For the Imitation models, brain encoding accuracy tracked closely with their behavioural imitation score, which measures the similarity between model and subject actions on recorded gameplay (**Figure 3d**). Strong correlations (Pearson's r > **[pending]**) were observed for all subjects except sub-03.

Together, these analyses show that task performance and brain encoding were linked during training, as brain encoding steadily improved as training progressed for both the PPO and imitation models.

% TODO(encoding): Figure 4.
:::{note} Figure 4 — pending (to be committed by the `encoding` component)
Cross-level correlations of brain encoding and task performance. **a**: PPO brain encoding versus game score across levels, shown separately for each subject. **b**: Imitation model brain encoding versus imitation score across levels, by subject. **c**: PPO game score versus imitation model score across levels, by subject. **d**: PPO and imitation model brain encoding across levels, showing near-perfect correlations.
:::

### Level patterns strongly predict brain encoding for fully trained models but not task performance

% TODO(encoding): across-level correlations, Imitation score vs brain encoding (range over
% subjects), and PPO vs Imitation brain encoding (range over subjects).
We examined next how task performance was associated with brain encoding accuracy, this time for fully trained models across different game levels. We first observed that task performance itself was only weakly associated with brain encoding accuracy across game levels. For the PPO models, correlations were weak or even negative (**Figure 4a**). For the Imitation models, correlations were also weak (**[pending]**) in most subjects, with the exception of sub-02 (**Figure 4b**).

To further investigate this lack of association, we compared the PPO and Imitation models across levels, separately in terms of performance or brain encoding (**Figure 4**), and a striking dichotomy emerged. PPO and Imitation models showed little correspondence in task performance (**Figure 4c**), suggesting that each faced different challenges. Yet their brain encoding scores were almost perfectly aligned (r = **[pending]**; **Figure 4d**). This pattern suggests that brain encoding quality was shaped more by the level itself than by model performance on that level.

## Aim 4: Out-of-distribution generalization of task performance and brain encoding

% TODO(author): this is the fourth aim, the draft says "third".
Our third aim was to assess how brain encoding and task performance generalize to out-of-distribution data. To do this, we measured game/imitation and brain encoding performance on two game levels excluded from training.

% TODO(encoding): Figure 5.
:::{note} Figure 5 — pending (to be committed by the `encoding` component)
Out-of-distribution evaluation. **a** Behavioral scores comparison between the average on within-distribution levels (red) and the scores and each of the OOD levels (orange and blue). For the PPO, the behavioral score is the game performance score. For the Imitation models, the score is the imitation score. **b** Brain encoding maps of the OOD levels, for each model (conv3 layer for all models but ResNet) and averaged over subjects. **c** Visual and dorsal attentional ROIs from the Yeo7 atlas. **d** Brain encoding map for the within-distribution levels, averaged over subjects and models. **e** Evolution of the brain encoding accuracy across training in the visual and dorsal attentional ROIs.
:::

### Training PPO models does not translate to out-of-distribution task performance, while the generalization of Imitation models was variable with clear benefits from training

In terms of game performance, for PPO, neither of the out-of-distribution levels benefited from training: the performance curves were flat across checkpoints, and fell outside of the distribution observed in the within-distribution level (**Figure 5a**, first graph). In terms of Imitation models, performance improved with training and fell within the within-distribution performance on one level (see orange curves **Figure 5a**), while the performance was lower than within-distribution on the other level and the effect of training was less pronounced (only apparent is sub-02, sub-05 and sub-06, see blue curves **Figure 5a**). Our results thus demonstrated that the behaviour of the PPO model is brittle, while the generalization of the Imitation models varied, although some benefits of training were generally observed.

### Brain encoding performance was severely degraded out-of-distribution for all models

Across all models, R² scores dropped substantially on out-of-distribution levels (**Figure 5b**). This decline was particularly severe for the ResNet proxy model, which frequently produced negative R² values, indicating a complete failure to generalize. Differences between models became more pronounced in this setting: PPO exhibited the best generalization on average, followed by the Untrained model, then the Imitation models. Regarding spatial distribution of R² scores, the visual and dorsal attention networks showed the highest generalization on average, which were already networks with high within-distribution encoding performance, see **Figure 5b**. The lack of generalization in game/imitation performance of the PPO and imitation alone does not explain the out-of-distribution collapse in brain encoding entirely, as similar failures were observed for both the Untrained model and the pretrained ResNet. This shows that the ridge regression layer itself lacked generalization ability, rather than the failure being solely due to the model's internal representations.

### Effect of training on brain encoding was apparent for PPO and Imitation models

% TODO(author): the caption puts the training curves in Figure 5e, the text says 5c.
PPO models evaluated at different training checkpoints showed small improvement in brain encoding performance, after an initial dip in performance (**Figure 5c**, left graph). The Imitation models benefitted more uniformly from the earliest phase of training (**Figure 5c**, middle graph). Finally, the behaviour of the ResNet proxy showed R2 in the negative range for most of the training for all subjects but sub-05, thus indicating an overall failure to learn generalizable features (**Figure 5c**, right graph).

Overall, we found that our within-distribution findings regarding game/imitation and brain encoding performance did not translate to out-of-distribution levels. This demonstrates that the models we tested are limited in scope and may not provide a valid inference of brain-like processing, as human behavior remains robust and generalizable across levels. In this sense, all tested models appeared misaligned with brain data when evaluated on out-of-distribution tasks.
