from psychopy.gui import DlgFromDict
from psychopy.visual import Window, TextStim, ImageStim
from psychopy.core import Clock
from psychopy.core import Clock, quit, wait
from psychopy.hardware.keyboard import Keyboard
from psychopy.event import Mouse
import os
import glob
import matplotlib.pyplot as plt
import random
import pandas as pd
import matplotlib
matplotlib.use('Agg')            # draw figures to files only, no windows
import matplotlib.pyplot as plt
import matplotlib


#Dialog box
exp_info = {'participant_id': '', 'session number': ''}
dlg = DlgFromDict(exp_info)

if not dlg.OK:
    print("User pressed 'Cancel'!")
    quit()

print(f"Started experiment for participant {exp_info['participant_id']} "f"with session number {exp_info['session number']}.")


win = Window(size=(1000, 700), fullscr=False)
clock = Clock()
mouse = Mouse(visible=False)
kb = Keyboard()
kb.clearEvents()


# Loading documents
# 'food' holds the image file name (e.g. Grapes.jpg or stimuli/Grapes.jpg), 'hilo' is Hi or Lo carbs, 'carb' is e.g. 22g
base_dir = "/Users/kriti/Documents/final project prog for psyc/" #this is the file
img_dir = "/Users/kriti/Documents/final project prog for psyc/stimuli/"   # this is the path to the images
foods = pd.read_csv("/Users/kriti/Documents/final project prog for psyc/foodlist3_edited_17thnov.csv") 
#this is the csv file with the foods and their carb content


# Welcome instructions
welcome_txt_stim = TextStim(win, text="Hiii, welcome to this experiment!", font="Arial")
welcome_txt_stim.draw()
win.flip()
wait(2.0)

# Instructions
instruct_txt = """
In this experiment, you will see pictures of different foods.

On each trial, decide whether you think the food is
Healthy or Unhealthy. You respond with the following arrow keys:

    HEALTHY = left
    UNHEALTHY = right

Please respond as quickly and as accurately as you can.

(Press 'enter' to start the experiment! Or press q to exit experiment.)
 """
# Show instructions and wait until response (return)
instruct_txt = TextStim(win, instruct_txt, alignText='left', height=0.085)
instruct_txt.draw()
win.flip()

while True:
    keys = kb.getKeys()
    if 'return' in keys:
        break  

fix_target = TextStim(win, '+')
remind_txt = TextStim(win, "left = HEALTHY        right = UNHEALTHY", pos=(0, -0.9), height=0.07)
carb_msg = TextStim(win, "Daily recommended carb intake is 200g", pos=(0, 0.85), height=0.09)
 
#Practice trials
n_practice = 4
practice_trial = foods.sample(n=n_practice)
 
for idx, row in practice_trial.iterrows():
 
    # Fixation
    fix_target.draw()
    win.flip()
    wait(1)
 
    # Create and draw image
    img_name = row['food'].removeprefix("stimuli/")
    stim_img = ImageStim(win, image=img_dir + img_name, units='height', size=0.5, pos=(0, 0))
    stim_img.draw()
    remind_txt.draw()
    win.flip()
    kb.clearEvents()
 
    # Wait for a response
    while True:
        keys = kb.getKeys()
        if 'q' in keys:
            win.close()
            quit()
        if 'right' in keys or 'left' in keys:
            if 'right' in keys:
                resp = 'right'
                feedback_txt = "You pressed UNHEALTHY"
            else:
                resp = 'left'
                feedback_txt = "You pressed HEALTHY"
            break  # break out of the loop!
 
    # Show the participant which response they pressed
    feedback = TextStim(win, feedback_txt, height=0.15)
    feedback.draw()
    win.flip()
    wait(1)
 
# End of the practice
practice_end_txt = """Practice finished!
 
(Press 'enter' to start the experiment!)"""
practice_end = TextStim(win, practice_end_txt, alignText='left', height=0.1)
practice_end.draw()
win.flip()
 
while True:
    keys = kb.getKeys()
    if 'return' in keys:
        break
 
results = pd.DataFrame(columns=["condition", "part", "trial", "food", "hilo", "carb", "press", "judgement", "rt"])
 
#Randomize which trial comes up first (carb mentioned or not)
# 'plain' = foods only, 'carb' = foods + carb content
# each participant randomly gets either plain first or carb first
conditions = ['plain', 'carb']
random.shuffle(conditions)
print(f"Order for this participant: {conditions}")
 
part = 0
 
#to keep track of what part was shown to the participant first
for cond in conditions:
    part = part + 1
 
    # Instructions for this part (the same for both parts)
    part_txt = """
You will see a food.
Is it HEALTHY (left) or UNHEALTHY (right)?
 
(Press 'enter' to start!)
 """
    part_stim = TextStim(win, part_txt, alignText='left', height=0.085)
    part_stim.draw()
    win.flip()
 
    while True:
        keys = kb.getKeys()
        if 'return' in keys:
            break
 
    # Shuffle the foods for this part
    food_trial = foods.sample(frac=1)
    i = 0
 
    # TRIAL LOOP
    for idx, row in food_trial.iterrows():
        trialclock = Clock()
 
        # Fixation
        fix_target.draw()
        win.flip()
        wait(1)
 
        # Create and draw image
        img_name = row['food'].removeprefix("stimuli/")   # keeps just the file name, e.g. Grapes.jpg
        stim_img = ImageStim(win, image=img_dir + img_name, units='height', size=0.5, pos=(0, 0))
        stim_img.draw()
        remind_txt.draw()
 
        # In the carb part also show the carb content and the recommendation
        if cond == 'carb':
            carb_off = "Carbs: " + str(row['carb'])
            carb_txt = TextStim(win, carb_off, pos=(0, -0.6), height=0.12)
            carb_txt.draw()
            carb_msg.draw()
 
        win.flip()
        kb.clearEvents()
        trialclock.reset()
 
        # Wait for a response
        while True:
            keys = kb.getKeys()
            if 'q' in keys:
                results.to_csv(base_dir + f"sub-{exp_info['participant_id']}_carb_output.csv")
                win.close()
                quit()
            if 'right' in keys or 'left' in keys:
                rt = trialclock.getTime()
                if 'right' in keys:
                    resp = 'right'
                    judgement = 'unhealthy'
                else:
                    resp = 'left'
                    judgement = 'healthy'
                break  # break out of the loop!
 
        # Save the trial
        row_out = [cond, part, i, row['food'], row['hilo'], row['carb'], resp, judgement, rt]
        results.loc[len(results)] = row_out
        results.to_csv(base_dir + f"sub-{exp_info['participant_id']}_carb_output.csv")
        i = i + 1
 
    # Short break after the first part only
    if part == 1:
        break_txt = TextStim(win, "Well done! Take a short break. (Press 'enter' to continue)", height=0.1)
        break_txt.draw()
        win.flip()
        while True:
            keys = kb.getKeys()
            if 'return' in keys:
                break
 
# Final screen
end_txt = TextStim(win, "Thank you for taking part in this experiment! Hope you have a good day ahead :)", font="Arial")
end_txt.draw()
win.flip()
wait(3)
win.close()          
 
# folder that contains the sub-<participant>_carb_output.csv files
base_dir = "/Users/kriti/Documents/final project prog for psyc/"
os.makedirs(base_dir + "results/figures", exist_ok=True)    

# Load all participant data in one file
data_files = glob.glob(base_dir + "sub-*_carb_output.csv")
print("Files found:", data_files)

if len(data_files) == 0:
    print("No data files found in " + base_dir)
    print("Check Downloads:", glob.glob("/Users/kriti/Downloads/sub-*_carb_output.csv"))
    quit()

data = pd.DataFrame()
for file in data_files:
    one = pd.read_csv(file)
    one['participant'] = file.removeprefix(base_dir + "sub-").removesuffix("_carb_output.csv")
    data = pd.concat([data, one])
   
print(data.columns)

#Clean the data
# (practice trials are not saved by the experiment, so there is nothing to drop)
# Rule: remove trials with no RT, RTs under 0.2 s, and RTs more than 3 SD above the mean
data = data.dropna(subset=['rt'])
data = data[data['rt'] >= 0.2]
rt_limit = data['rt'].mean() + 3 * data['rt'].std()
data = data[data['rt'] <= rt_limit]

# Percentage of unhealthy for each participant in each condition
participant_df = pd.DataFrame(columns=['participant', 'condition', 'percent_unhealthy'])

for p in data['participant'].unique():
    for cond in ['plain', 'carb']:
        d = data[(data['participant'] == p) & (data['condition'] == cond)]
        percent = (d['judgement'] == 'unhealthy').mean() * 100
        participant_df.loc[len(participant_df)] = [p, cond, percent]

#create a summary table (mean, SD, SE, n) 
summary = pd.DataFrame(columns=['condition', 'n', 'mean_percent_unhealthy', 'sd', 'se'])

for cond in ['plain', 'carb']:
    d = participant_df[participant_df['condition'] == cond]
    n = len(d)
    m = d['percent_unhealthy'].mean()
    sd = d['percent_unhealthy'].std()
    se = sd / (n ** 0.5)
    summary.loc[len(summary)] = [cond, n, m, sd, se]

print(summary)
summary.to_csv(base_dir + "results/summary_by_condition.csv", index=False)

plain_df = participant_df[participant_df['condition'] == 'plain']
carb_df = participant_df[participant_df['condition'] == 'carb']

### FIGURE 1: main effect (bar = mean, error bar = SE, dots = individual participants) 
plt.figure()
plt.bar(0, summary.loc[0, 'mean_percent_unhealthy'], yerr=summary.loc[0, 'se'], capsize=8,
        color='tab:blue', alpha=0.6, label='Foods only (mean ± SE)')
plt.bar(1, summary.loc[1, 'mean_percent_unhealthy'], yerr=summary.loc[1, 'se'], capsize=8,
        color='tab:orange', alpha=0.6, label='Foods + carb information (mean ± SE)')

for idx, row in plain_df.iterrows():
    plt.scatter(0 + random.uniform(-0.1, 0.1), row['percent_unhealthy'], color='black', s=20)
for idx, row in carb_df.iterrows():
    plt.scatter(1 + random.uniform(-0.1, 0.1), row['percent_unhealthy'], color='black', s=20)
plt.scatter([], [], color='black', s=20, label='Individual participants')

plt.xticks([0, 1], ['Foods only', 'Foods + carb information'])
plt.ylim(0, 100)
plt.xlabel("Condition")
plt.ylabel("Foods judged unhealthy (%)")
plt.title("Did showing the carb content change healthy vs unhealthy responses?")
plt.legend(loc='lower right', fontsize=8)
plt.savefig(base_dir + "results/figures/percent_unhealthy_by_condition.png", dpi=300, bbox_inches='tight')
plt.close()

### FIGURE 2: distribution of the measure (participants' % unhealthy) ###
plt.figure()
plt.hist(plain_df['percent_unhealthy'], bins=10, range=(0, 100), alpha=0.6,
         color='tab:blue', label='Foods only')
plt.hist(carb_df['percent_unhealthy'], bins=10, range=(0, 100), alpha=0.6,
         color='tab:orange', label='Foods + carb information')
plt.xlabel("Foods judged unhealthy (%)")
plt.ylabel("Number of participants")
plt.title("Distribution of % unhealthy responses")
plt.legend()
plt.savefig(base_dir + "results/figures/percent_unhealthy_distribution.png", dpi=300, bbox_inches='tight')
plt.close()

data_files = glob.glob(base_dir + "sub-*_carb_output.csv")
print("Files found:", data_files)


