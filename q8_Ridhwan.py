prompt_a = """
I am a marketing manager at a retail company and we have just finished 
a three-month campaign. My team has collected customer feedback through 
an online survey and we now have about 500 responses stored in a 
spreadsheet. Each response includes the customer's age group, the 
product they purchased, their satisfaction rating from 1 to 5, and a 
short written comment. I need to present the findings to our CEO next 
Friday in a way that is easy to understand. Can you analyse this data 
for me, highlight which age groups and products have the lowest 
satisfaction scores, identify the most common complaints from the 
written comments, and summarise everything in a short paragraph I can 
use as an executive summary?
"""

prompt_b = """
Role: You are a data analyst helping a retail marketing team.
Task: Analyse customer survey data from a 3-month campaign.
Data: 500 responses containing age group, product purchased, 
satisfaction rating (1-5), and written comments.
Steps:
1. Identify age groups and products with the lowest satisfaction scores.
2. Extract the most common themes from the written comments.
3. Summarise findings in an executive summary paragraph.
Audience: CEO presentation on Friday.
Constraints: Keep the summary concise and free of technical jargon.
"""


# Task 1
# Read both prompts above carefully, then answer the questions below as comments.

# Q8a: Which prompt do you think will get a better response from an AI?
# Your answer: Prompt_b

# Q8b: Give TWO reasons to support your choice.
# Your answer (Reason 1): It has a clear step-by-step instruction prompt for AI to decipher
# Your answer (Reason 2): It has an added point on constraints to guide AI to tailor an appropriate response, keeping it concise and comprehensive to Senior Leadership (straight to the point). Information that is good in decision-making.

# Q8c: What is ONE strength of the prompt you did NOT choose?
# Your answer: The strength of prompt A is that it included this phrase "identify the most common complaints from the written comments" whereas prompt B has a more generic request on finding the common themes in written comments. This shows that Prompt A is more focused on understanding customer complaints (more problem solving approach) but Prompt B takes a more generic feedback collection approach (neutral approach), absorbing both positive and negative themes. Prompt A also provided a better picture of the business context which would help AI generate industry-related information.


# Task 2
# Rewrite either prompt by borrowing ONE element from the other
# to make it stronger. Explain what you borrowed and why.
# Your answer:

Role: You are a data analyst helping a retail marketing team to analyse data to present findings to the CEO next friday.
Background: We have collected customer feedback through 
an online survey after a 3-month campaign with 500 responses stored in a 
spreadsheet. 
Task: Analyse customer survey data from a 3-month campaign, identifying trends, anomalies, and generating insights and possibly solutions.
Data: 500 responses containing age group, product purchased, 
satisfaction rating (1-5), and written comments.
Steps:
1. Identify age groups and products with the lowest satisfaction scores.
2. Extract the negative inclined comments/complaints and sort them in themes from the written comments. Identify the top 5 complaints
3. Extract the positive inclined comments/feedback and sort them in themes from the written comments.
3. Summarise findings in an executive summary paragraph.
Audience: CEO presentation on Friday.
Constraints: Keep the summary concise and free of technical jargon and comprehensible for Senior Leadership, especially for decision-making.

Rationale: I wanted to provide a detailed business background for AI to understand the background and to tailor insights accordingly. Additionally, I also wanted to provide the Senior Leadership with more holistic view on both positive and negative feedback as positive feedback could be lessons learnt to shape scalable solutions to address negative feedback.
