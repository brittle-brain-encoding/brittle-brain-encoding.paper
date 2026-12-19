# Methods

## Dataset

**Participants.** This study utilizes the *Mario* dataset, publicly available through the Courtois NeuroMod (CNeuroMod) project. As not all participants in the broader project completed every task, we focused on those who completed the *Mario* protocol. This dataset explores behavioral and neural correlates of video game play and includes five participants (sub-01, sub-02, sub-03, sub-05, and sub-06; two females, three males) who played *Super Mario Bros.* (*SMB*; Nintendo, 1985) inside an MRI scanner.

While not a central focus of this study, prior videogame experience may have influenced the results. Two participants (sub-01 and sub-02) reported regular videogame play and one participant (sub-06) reported no regular videogame practice but played another retro platformer called Shinobi III: Return of the Ninja Master (RotNM; Sega, 1993) that she practiced for 10+hours as part of a prior CNeuroMod experiment (shinobi dataset) {cite:p}`boyle2020courtois`.

% TODO(refs): Esteban et al., 2019 (fMRIprep) and Urchs et al., 2019 (MIST) are cited
% in the draft but absent from its bibliography: add them to references.bib.
**MRI acquisitions and processing.** About 15 hours of fMRI data were acquired per participant on a 3T Siemens Prisma Fit scanner (temporal resolution: TR = 1.49 s; spatial resolution: 2 mm isotropic) and preprocessed with *fMRIprep* (Esteban et al., 2019; version v20.2 LTS). After spatial smoothing (FWHM = 5 mm), functional MRI time series were denoised using Nilearn with the following strategy:

```python
load_confounds(nifti_path, strategy=["motion", "high_pass", "wm_csf", "global_signal"], motion="basic", wm_csf="basic", global_signal="basic", demean=True)
```

Functional MRI data were then projected onto the MIST atlas using the *NiftiLabelsMasker* in Nilearn. We selected the MIST atlas variant with the highest resolution (1097 parcels), covering the grey matter, including the cerebellum, basal ganglia, and thalamus (Urchs et al., 2019).

**Videogame task.** The participants were recorded while they played 22 levels of *SMB,* a side-scrolling platformer developed by Nintendo. The general objective of the game is to progress rightward through each level while avoiding obstacles and enemies. In the initial *discovery* phase, participants played each level in the original game sequence, with unlimited attempts until they completed it once. Once all 22 levels were unlocked, participants entered a *practice* phase, in which levels were presented in a random order. For each level, participants had a single attempt with up to three lives to complete it before a new level was randomly selected.

**Videogame set-up.** All participants used a custom MRI-compatible video game controller, designed by the CNeuroMod team using 3D-printed plastic and fiber optics. The controller connected via USB to the stimulation computer {cite:p}`harel2023gamer`. The video game was played on a console emulator using OpenAI's *gym-retro* library {cite:p}`nichol2018gotta`, a Python-based platform supporting emulators for over 10 retro consoles and thousands of games. Built on *gym* {cite:p}`brockman2016openai`, a reinforcement learning library, *gym-retro* integrates console emulators via the Libretro API (<https://www.libretro.com/>). This setup enables both artificial and human agents to play retro games from saved states while providing Python API access to the game's RAM. *SMB* was played and recorded at 60 Hz. Since the game is fully deterministic, only player inputs (button presses) were recorded, allowing for precise reconstruction of gameplay video streams.

**Train/validation/test splits.** fMRI data, button presses, and frame data from 20 of the 22 levels were divided into training, validation, and test sets. The training, validation, and test sets consisted of 80%, 10%, and 10% of the game runs, respectively, maintaining similar proportions of runs from each of the 20 levels and a balanced distribution of completed/failed runs. The remaining two held-out levels were used as an out-of-distribution set to assess model generalizability.

## Model Inputs

For all models except ResNet, the input is a sequence of 16 consecutive frames (60 Hz), preprocessed using the mapping function introduced by {cite:t}`mnih2015human`, a widely used method for video game reinforcement learning tasks. This preprocessing converts images to grayscale, downsamples spatial resolution to 84 × 84 pixels, and applies temporal downsampling to four frames while also computing the maximum pixel value between two consecutive frames to avoid flickering. The resulting preprocessed input is a (4 × 84 × 84) tensor.

The ResNet model takes raw frames as input, with temporal downsampling to 3.75 Hz to match the sampling frequency of the non-overlapping 16-frame window used in the base architecture.

## Models

All models in this study share the same base architecture, except for the pretrained ResNet baseline model. The base architecture consists of four convolutional layers followed by a fully connected layer (see **Figure 1c**). The total parameter count of this shared base is 619,264. Each model includes an additional fully connected output layer, whose dimensionality depends on the number of outputs required by its training objective.

**PPO model:** The PPO model follows a reinforcement learning procedure using the PPO algorithm {cite:p}`schulman2017proximal`. The model's objective is to maximize rewards while interacting with the game. The reward function incentivizes the agent to complete levels by rewarding rightward movement and score increases while penalizing time spent and losing a life. The output layer maps to a one-hot vector representing 12 possible actions. Training occurs across all 20 selected levels, with each rollout starting from a random position, ensuring exposure to all parts of the training levels. The total parameter count of the PPO model is 625,933.

**Imitation models:** Five Imitation models were trained, one per participant, using a supervised learning approach based on each player's button presses. These models perform a *behavioral cloning* task, predicting which action the player took. The output layer maps to a binary vector representing which of six buttons were pressed. Each model is trained on video frames and button press data from its corresponding subject's gameplay. Given a 16-frame sequence input, the model predicts the button presses in the next frame. The total parameter count of the Imitation models is 625,420.

**ResNet model**: The pretrained *ResNet152v2* model {cite:p}`he2015deep` is a convolutional neural network (CNN) with residual connections, trained on the *ImageNet1K* dataset (1.28 million images, 1,000 categories). This model is purely vision-based, trained to recognize object categories in natural images rather than video game frames. Unlike the other models, only a single layer of ResNet (the 145th) was used for brain encoding, as it was chosen to generate targets for the ResNet proxy model. This deeper layer was selected because it contains high-level semantic representations rather than low-level visual features. It is the only model in the comparison that is not sharing the same architecture and training data distribution as the other models. The total parameter count of the ResNet is 60,192,808.

**ResNet proxy model**: The *ResNet proxy model* was designed to replicate the representational space of the ResNet model while being trained on the same data distribution as the other models. It was trained in a supervised manner: for each 16-frame gameplay sequence, the final frame was passed through ResNet, and activations from its 145th layer were recorded. An incremental PCA was fitted on 20% of the training dataset to retain the top 1,000 principal components of these activations. The ResNet proxy model was then trained to predict these principal components. Using a proxy model instead of ResNet152v2 mitigates biases arising from differences in training datasets and architecture, ensuring a fairer comparison of brain encoding performance. The total parameter count of the ResNet proxy model is 1,132,264.

**Untrained model**: The *Untrained model* is a model with randomly initialized weights. It is not intended as an estimate of chance level, as it still processes game images. While applying random transformations to pixel values, it retains information from the images, producing arbitrary but structured representations. This model serves as a baseline to assess whether trained models produce representations more aligned with brain activity than random transformations of the same input.

% TODO(encoding): Figure 1 (study overview) is a static image; the encoding component
% must commit it, then replace this block with :::{figure} data/encoding/... (label fig-overview).
:::{note} Figure 1 — pending (to be committed by the `encoding` component)
**Overview of the study methods.** fMRI data from subjects playing Super Mario Bros **(a)** is processed and reduced to time series with a brain parcellation **(b)**. Artificial models are trained with different objectives and tested for their ability to predict brain activity, using different objectives during training **(c)**: reinforcement learning, behavioural cloning and visual supervised learning (ResNet variants). Brain encoding performance **(d)** is evaluated both within-distribution (on the game levels used for training) and out-of-distribution (on game levels not seen during training), highlighting each model's ability to generalize beyond their training data **(e)**.
:::

## Brain encoding

For each model, subject, and layer, brain encoding was performed by extracting the activations from the layer of interest, convolving these activations with a model of the hemodynamic response function (HRF), and fitting a ridge regression to predict brain activity. The regression targets were the preprocessed BOLD time series, projected into parcels defined by the MIST atlas. Ridge regression was trained on each subject's training set using a grid of alpha values (10{sup}`k` with k ranging from -1 to 6). The optimal alpha was selected based on the lowest mean squared error (MSE) on the subject's validation set. The brain encoding performance, reported in terms of the coefficient of determination (R²), was evaluated on either the test set or the out-of-distribution (held-out levels) set.

The HRF model used was the SPM canonical HRF as implemented in the nilearn Python library. Brain encoding was performed on all layers of each model, except the first and final layers. The first layer, due to its high dimensionality, was computationally expensive and yielded relatively poor encoding accuracy in preliminary analyses. The final layer was excluded because its dimensionality and function varied across models depending on their respective training objectives.

## Task performance metrics

**Brain encoding.** To assess how well each model predicts brain activity, we used the coefficient of determination (R²) between the original and predicted BOLD time series in each parcel of the MIST atlas. R² reflects the proportion of variance in the original signal explained by the predicted signal. A perfect prediction yields an R² score of 1, while a score of 0 indicates that the model does no better than predicting the mean signal. Negative R² values can occur when the prediction is worse than the mean, indicating uncorrelated or misleading variance in the prediction.

**Game performance.** To evaluate gameplay ability, each model was used to play each level 20 times for a maximum of 5000 frames (approximately 1 minute and 23 seconds). If the agent reached a game over before the time limit, it restarted with a new set of three lives. Since all levels are linear with the goal of progressing to the right, the maximum distance reached from the beginning of the level serves as a reliable proxy for task success. Game performance is reported as the average of the maximum distances reached across the 20 runs per level, averaged again across all levels.

**Behavioral imitation.** To measure how closely the models' actions align with human behavior, we use a behavioral imitation score. This is computed by feeding the models sequences of frames from a subject's gameplay recording, and comparing the predicted button presses to the actual button presses from the human player. The score is calculated as the average F1 score per button, averaged over buttons. The "up" and "down" buttons are excluded from this metric, as they are rarely used and not required to complete most levels.

## Regions of interest

To characterize the spatial distribution of brain encoding R² scores, we report not only parcel-wise maps but also scores averaged over functionally relevant regions of interest (ROIs).

Seven ROIs were derived from the Yeo7 network atlas {cite:p}`yeo2011organization`, corresponding to the following large-scale functional networks: visual, dorsal attention, sensorimotor, ventral attention, default mode, fronto-parietal, and limbic (see [Supplementary Material I](supplementary.md)).

The remaining five ROIs were defined using two vision localizer tasks completed in the scanner by three of the five participants (sub-01, sub-02, and sub-03). For sub-05 and sub-06, the regions derived from the data of sub-01 were used. The V1, V2, and V3 ROIs were identified using a retinotopy task adapted from {cite:t}`kay2013compressive` and implemented in PsychoPy. Voxel-wise population receptive fields were estimated using the *analyzePRF* MATLAB toolbox {cite:p}`kay2013compressive`, and subject-specific ROIs were refined using group atlas priors with *Neuropythy* (<https://github.com/noahbenson/neuropythy>) {cite:p}`benson2018bayesian`.

% TODO(author): the draft says the ROIs for sub-01 are shown in Figure 3, but Figure 3
% is about training effects. Which figure is meant?
The fusiform face area (FFA) and parahippocampal place area (PPA) were identified using a PsychoPy implementation (<https://github.com/NBCLab/pyfLoc>) of the fLoc task developed by the Stanford VPN Lab {cite:p}`stigliani2015temporal`, with stimuli sourced from the fLoc functional localizer package (<https://github.com/VPNL/fLoc>). ROI boundaries were defined from subject-specific contrasts, identifying voxels with preferential responses to specific stimulus categories. These contrasts were constrained within group-derived parcels of category-selective regions based on {cite:p}`julian2012algorithmic`. The V1, V2, V3, FFA, and PPA ROIs for sub-01 are shown in **Figure 3**.

For each ROI, parcel-wise R² maps were projected back to MNI voxel space, and the ROI masks were applied to compute average R² values per region.
