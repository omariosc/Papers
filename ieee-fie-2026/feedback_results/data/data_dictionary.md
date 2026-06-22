# Data Dictionary

## Column Descriptions

| Column Name | Description | Data Type |
|-------------|-------------|----------|
| ID | Unique response identifier | int64 |
| Start time | Timestamp when survey was started | datetime64[ns] |
| Completion time | Timestamp when survey was completed | datetime64[ns] |
| Email | Email address (anonymized) | object |
| Reason for attending? Please tell us why you wanted to take part in the day. | Open-ended response about motivation for attending | object |
| Name of school/ college | School or college name (normalized) | object |
| Team Name | Team name (normalized) | object |
| Where did you hear about the event? | Recruitment channel | object |
| Overall | Overall satisfaction rating (Fully/Partly/Not really) | object |
| Group work/ practical activity | Rating for group work session (Fully/Partly/Not really) | object |
| Presenting/ sharing work | Rating for presentation session (Fully/Partly/Not really) | object |
| Campus Tour | Rating for campus tour (Fully/Partly/Not really) | object |
| Ambassador Q&A | Rating for ambassador Q&A session (Fully/Partly/Not really) | object |
| What was most enjoyable and what will you take away from the day? | Open-ended response about key takeaways | object |
| I have a better understanding of computer science courses at Leeds | Agreement scale (Strongly agree/Agree/Disagree/Strongly disagree) | object |
| I am more familiar with a hackathon event | Agreement scale (Strongly agree/Agree/Disagree/Strongly disagree) | object |
| I feel more confident using Canva/ Figma/ Powerpoint/ GenAI Tools | Agreement scale (Strongly agree/Agree/Disagree/Strongly disagree) | object |
| I am more familiar with The University of Leeds campus | Agreement scale (Strongly agree/Agree/Disagree/Strongly disagree) | object |
| I have a better understanding of AI | Agreement scale (Strongly agree/Agree/Disagree/Strongly disagree) | object |
| I feel more confident working creatively | Agreement scale (Strongly agree/Agree/Disagree/Strongly disagree) | object |
| apply for a Computer Science degree | Likelihood of applying for CS degree (Very likely/Quite Likely/Not very likely/Very unlikely) | object |
| apply for a STEM degree using Maths & Physics | No description available | object |
| apply for a Computer Science degree at the University of Leeds | Likelihood of applying to Leeds CS (Very likely/Quite Likely/Not very likely/Very unlikely) | object |
| apply for a STEM degree at the University of Leeds | Likelihood of applying to Leeds STEM (Very likely/Quite Likely/Not very likely/Very unlikely) | object |
| apply for a Degree Apprenticeship/ alternative option to university | Likelihood of alternative route (Very likely/Quite Likely/Not very likely/Very unlikely) | object |
| Reason for not applying to the University of Leeds. | Open-ended response about barriers to Leeds application | object |
| Are there any improvements that could be made? Any other comments. | Open-ended response with suggestions | object |
| Is_Winning_Team | Boolean flag indicating if team was a winner (Cookies, Wahid FC, or I Use Arch BTW) | bool |
| Completion_Duration_Minutes | Time taken to complete survey in minutes | float64 |

## Scale Definitions

### Session Rating Scale
- **Fully**: Fully satisfied/engaged
- **Partly**: Partially satisfied/engaged
- **Not really**: Not satisfied/engaged

### Agreement Scale
- **Strongly agree**: Complete agreement with statement
- **Agree**: General agreement with statement
- **Disagree**: General disagreement with statement
- **Strongly disagree**: Complete disagreement with statement

### Likelihood Scale
- **Very likely**: High likelihood of action
- **Quite Likely**: Moderate likelihood of action
- **Not very likely**: Low likelihood of action
- **Very unlikely**: Minimal likelihood of action

## Winning Teams
The following teams were identified as winning teams:
1. **Cookies**
2. **Wahid FC**
3. **I Use Arch BTW**
