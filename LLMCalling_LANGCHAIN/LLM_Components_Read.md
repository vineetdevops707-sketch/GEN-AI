##LLM Components ##

What is context window?

The maximum number of token used in single request including input and output token.

There is no fixed context value, it depend upon what type of model we are using.

Context window== LLM workspace

We can add context window to LLM process and manage token in each request.

    input   ———\>Model

    output \<——Model

Suppose LLM Context window limit is 10000

——-User A———————

Previous token cosumeed 1000

Current token cosumed 500

Instruction token 1000 (It means, we give prompt like act as DevOps engineer, network engineer and etc)

Balance token 7500.

Once 10000 token consumed then LLM model will give message context window full. Then open new chat this chat at as new User. There again you will get 10000 token.

Top K : Top K controls the number of possible words.

Example : A bird sit on ______.

Option are

Branch >>>>Closer answer 1st >>45%

car >>>>Closer answer 2nd >>25%

road 15%

bike 10%

fence 5%

If we set Top-k=1 >>Most likely word consider

A bird sit on Branch.

If we set Top-k=3

Branch,Car and bike

By default TOP-K value is 40 on LLM

Top-p :Control total probability range of word to consider.

Range is 0-1

0.8 is 80%

Branch 45%

car 25%

road 15%

Top_p=0.3

Branch

car

Top_p=0.3

Top_k=1

Branch

Temperature : It controls how stongly the model prefers most likely words.

Temperature range is 0-2

Low temp —0.3 (most liked word)  >>Branch

Medidum temp 1 (model prefer high probability words)  >>Branch,car

High Temp 1.5 (model more creativity)



Context window : Maximum number of token used in single request including input and output token.

Top_k : Fixed no. of possible words

Top_p: Probability range of possible words

Temperature : Randomness and creativity
