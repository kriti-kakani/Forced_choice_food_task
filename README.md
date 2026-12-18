
# **Forced Choice Task: Does Carbohydrate Information Change How Healthy Foods Seem?**

The following repository is a complete experimental task examining if carbohydrate labels on food impact the healthiness rating amongst participants. Participants see food pictures one at a time and classify each one with a single key press. In one block, only the picture is shown. In the other block, the picture comes with its carb content and a reminder of the daily recommended intake (200 g). Every participant completes both blocks, in a random order. 

# Background

The task is a speeded two-alternative forced-choice (2AFC) categorisation task. On every trial a single stimulus (a food image) appears, and the participant must place it in one of two categories (healthy or unhealthy) by pressing one of two keys. Rating food images for healthiness is widely used in decision science to measure how people evaluate foods before choosing them (Hare, Camerer & Rangel, 2009). 

Nutrition labels, calorie and macronutrient values of foods changes how people evaluate food. A meta-analysis of randomised studies found that labelling systems can shift food choices, although the effects vary depending on the format of the label (Cecchini & Warin, 2016). What is less clear is whether a single number, such as carbohydrate content, changes people's immediate perception of a food's healthiness, especially if they are conscious about their carbohydrate consumption, as influenced by low carb or keto diets.

# 1. Project overview

This experiment shows carb content next to a daily reference value, and measures whether it changes healthy/unhealthy judgements of the same set of foods. It has a within-subjects design in which each participant judges every food both with and without the label. The design could later be extended to compare groups. For example, people managing their carbohydrate intake (such as people with diabetes or on low-carb diets) may be more sensitive to the label than the general population.


# 2. Hypothesis

Participants will judge a higher percentage of foods as unhealthy when carb information is shown than when only the food picture is shown. Pairing an explicit carb value with a 200 g daily limit should make the carbohydrate cost of each food more salient.

H1: mean % unhealthy (Foods + carb information) > mean % unhealthy (Foods only)
H0: no difference between conditions

# 3. Task design

Independent variable: 

- Foods only (plain) vs Foods + carb information (carb), manipulated within subjects

Dependent variables

- Percentage of foods judged unhealthy (main outcome)
- Reaction time (RT) per judgement

Recorded for further analysis

- Carb category of each food (hilo: Hi vs Lo)
- Block order (part: whether the condition came first or second)

- What each trial looks like:

 ┌───────────────┐     ┌─────────────────────────────────────┐     ┌──────────────────────┐
 │               │     │ Daily recommended carb intake is 200g│     │                      │
 │               │     │                         (carb block) │     │                      │
 │       +       │ ──► │            [food image]              │ ──► │ You pressed HEALTHY  │
 │               │     │          Carbs: 22g  (carb block)    │     │                      │
 │               │     │  left = HEALTHY   right = UNHEALTHY  │     │                      │
 └───────────────┘     └─────────────────────────────────────┘     └──────────────────────┘
     Fixation                  Stimulus + response                    Feedback
     1000 ms                   until key press (no limit)             1000 ms, practice only

     
# 4. Experimental blocks
1. Dialog box: participant ID and session number
2. Welcome screen (2 s) and instructions
3. 4 practice trials: random foods, with feedback, not saved
4. Block 1: either plain or carb, chosen at random
5. Break screen
6. Block 2: the other condition
7. Thank-you screen (3 s)

Each main block shows every food in the food list exactly once, in a newly shuffled order. Total main trials = 2 × the number of foods in foodlist3_edited_17thnov.csv. The results are processed and saved after the thank you screen goes away.

# 5. Parameter customisation
- Practice trials. Change n_practice to give more or less practice. Practice data is never saved, so this does not affect the output file.
- Timing. The fixation and feedback durations are set by the wait() calls. A response deadline could be added by breaking out of the response loop once trialclock.getTime() exceeds a limit. Note that rt would then need a missing value for trials with no response.
- Reference value. The 200 g recommendation is plain text in carb_msg. It can be changed to a different guideline, or removed, to test whether the carb number alone has the same effect.
- Food set. Any CSV with the columns food, hilo and carb, plus matching images in stimuli/, can be used without changing the code. Swapping carb for another nutrient (sugar, calories, fat) would only require editing the "Carbs: " label.
- Keys. If the response keys are changed, update the instruction text and remind_txt too, so participants are shown the correct mapping.
- Full screen. For real data collection, set fullscr=True so that other windows and notifications cannot distract participants.

# 6. Data dictionary

(unnamed first column)	int	Row index written by pandas. It can be ignored.
* condition	-->	plain = foods only; carb = foods + carb content and 200 g reminder
* part -->	Block order: 1 = first block, 2 = second block
* trial --> Trial number within the block, starting at 0
* food	-->	Image file name of the food shown
* hilo	-->	Carb category from the food list: Hi or Lo carb
* carb	-->	Carb content (e.g. 22g). It is recorded on every trial but shown on screen only in carb trials.
* press	-->	Key pressed: left or right
* judgement	-->	Meaning of the key: healthy or unhealthy
* rt --> Reaction time in seconds, from image onset to key press

# 7. Running the experiment
- Update the file paths. At the top of Prog_for_psyc_code.py, change base_dir, img_dir and the pd.read_csv(...) path to where the project folder is on your computer. Also update base_dir in the analysis section. I have specifically given all document lines under #Loading documents in line 36.

- Open a terminal in the project folder and run:
bash
python Prog_for_psyc_code.py

- Alternatively, open the file in PsychoPy Coder and click Run.

- Enter the participant ID and session number in the dialog box.

- Follow the on-screen instructions.

Note on participant IDs. Data is saved to sub-<participant_id>_carb_output.csv after every trial, so nothing is lost if the experiment stops early. Running the same ID again overwrites that file, so use a new ID for each participant.

# 8. During the experiment
Key	Actions: 
Left arrow for the food is healthy
Right arrow	for the food is unhealthy
Enter	to move past the instruction, practice-end and break screens
Q to quit early during practice or main trials. Data collected so far is saved.

# 9. Analysis

The analysis is the second half of "Prog_for_psyc_code.py" and runs automatically after the experiment window closes. It re-analyses every participant file in base_dir each time it runs.

Here is an example of the CSV for each participant:
<img width="720" height="847" alt="Screenshot 2026-12-18 at 2 52 34 PM" src="https://github.com/user-attachments/assets/3af19fb2-16db-4141-848b-8ec89ac50de1" />

Here is an example of the two figures generated from the results:

Figure 1: % of foods judged unhealthy by condition

Percent of foods judged unhealthy in each condition

<img width="1868" height="1361" alt="percent_unhealthy_by_condition" src="https://github.com/user-attachments/assets/e6247798-241b-4e6b-9574-c7311401ec8b" />
The participant judged about 40% of foods as unhealthy when only the picture was shown, compared with about 73% when the carb content was also displayed, a rise of roughly 33 percentage points that is in the direction predicted by H1.

Figure 2: Distribution of % unhealthy responses

Distribution of percent unhealthy responses

<img width="1702" height="1361" alt="percent_unhealthy_distribution" src="https://github.com/user-attachments/assets/36c4999e-e10a-407d-8d5f-5ab2ed9f487a" />
The participant's score falls in the 40–50% bin for Foods only and the 70–80% bin for Foods + carb information, so the two conditions do not overlap. With more participants, this histogram will show how much people vary and whether the carb distribution is consistently shifted to the right.

Hope you enjoy the experiment!

References:
Hare, T. A., Camerer, C. F., & Rangel, A. (2009). Self-control in decision-making involves modulation of the vmPFC valuation system. Science, 324(5927), 646–648.
Cecchini, M., & Warin, L. (2016). Impact of food labelling systems on food choices and eating behaviours: A systematic review and meta-analysis of randomized studies. Obesity Reviews, 17(3), 201–210.

