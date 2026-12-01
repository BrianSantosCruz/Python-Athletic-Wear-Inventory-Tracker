# Written Reflection


## Assumptions (Question, Assumption, Risk)


1. Assumption 1
   - **Question:** What amount of stock causes a product to be labeled as low?
   - **Assumption:** I will estimate that low stock is around a quantity of 10.
   - **Risk:** If this is wrong, the real low amount will be overlooked, and my code may overlook when a product is low altogether. I would ask the stakeholder and check in comparison with the amount of other similar products.
2. Assumption 2
   - **Question:** What do the empty lines in the datafile mean?
   - **Assumption:** The empty lines in the datafile are simply for spacing, but must be taken into consideration when counting lines.
   - **Risk:** If this is wrong, I can easily miss or format information incorrectly, messing up outputs and results that the manager needs. I would check the outputs and see if the two empty lines are accounted for, and edit code in response.

## The 3+ edge cases you found and handled


1. Line 25 had no text at all. My code skips the line and prints out that it is blank/invalid.
2. Line 64 uses periods instead of commas, so Python can't separate it into three parts. My code skips it and says formatting is invalid.
3. Line 142 wants to remove 15 swim goggles when we only have 3. My code skips it and says that there's not enough swim goggles in stock.

## Function scope


A variable created inside a function doesn't change a variable with the same name in a different one because variables created inside a function only exist inside of its respective function. So many different functions would break, specifically ones used in my code such as x. They would be overwritten constantly by others.

## Search complexity: linear scan vs. dict lookup


My items are stored in a **list** (items = []) and find_item looks through the data file one object at a time until the target is found. This is O(n), because it is a linear scan that searches one by one. If the inventory were to grow that large, find_item would check up to 400 times as many objects and it would be very much slower.

## AI-assisted edge-case discovery


I would give the AI a prompt about finding different edge cases based on the formatting provided. I would check its suggestions by clicking any available links that display trusted websites that confirm the code is trustworthy, and I could also test these faulty lines separately in a smaller, made-up datafile.

## One real AI prompt, checked


```text
can you explain to me how we can deal with the edge case of a blank line with no data in it? don't provide code, simply explain what can be done.
```

- **Technique:** Task, context, and output. The prompt gives a clear task of explaining, the context of the edge case, and a request for an output that explains.
- **What came back:** "To handle a blank line without crashing, first strip away any hidden spaces or newline characters from the ends of the line. Next, check if the cleaned text is completely empty before trying to split it by commas or read any command words—if it is empty, return a signal (like `None`) so the main loop knows to skip that line, print a message explaining why it was skipped, and move on to the next line."
- **How I checked it:** I checked what my code did when it hit Line 25, and how it responded to the empty line.
- **What the check showed:** The explanation helped me figure out what to do, and the code worked for Line 25. It eventually ended up working for the other blank lines in the datafile.
