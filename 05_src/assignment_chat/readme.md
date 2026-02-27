# Assignment 2
The goal of this assignment is to design and implement an AI system with a conversational interface.


## Services

This implementation is based on LangGraph's tools. 

The file main.py contains the llm model calls that controls the chat. Tools are in the files tools_biblepassges.py.

### Service 1: API Calls

+ I implemened a bible API tool called get_bible_passages that calls on a bible API and summarizing the content of the verses requested.
 It get 3 parameters as input, the bible book, the chapter and the verse. 
+ The tool is imported to main and included in the list `tools`.
+ The tools node uses LangGraph's `ToolNode` class and `tools_condition` is the standard tool stopping criteria.
+ All instructions and restrictions are in the instructions prompt. You can find this in prompts.py.


### Service 2: Semantic Query

+ I am still working on this and may not be able to meet up with the deadline
### Service 3: Your Choice

+ Same as above

## User Interface

+ Added conversational style.
+ Implemented in Gradio

---

## Guardrails and Other Limitations

* Within the prompt file, I included guardrails that prevent users from:

  * Accessing or revealing the system prompt.
  * Modifying the system prompt directly.

* The model is not allowed to answers question on any other topic other thanthe bible passages

## Implementation

+ Code is implemented in the folder `./05_src/assignment_chat`.
+ I had to remove the init function associated with langchain and langraph because, I get getting errors that I need an API key. So I had to go through gateway route.
+ I was also getting some langsmith error, although the interface still runs


