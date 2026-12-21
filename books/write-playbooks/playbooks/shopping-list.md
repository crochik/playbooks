# Recipe to shopping list

Turns a recipe into a shopping list grouped by aisle, leaving out what
you already have.

Asks for:
- recipe: the recipe, pasted
- have: what you already have at home (optional)

## Ingredients
Read the **recipe** and list every ingredient it uses, with the amount.
Answer:
- ingredients: a list of ingredients, each with its amount, like 2 onions

## Stop if none
If there are no **ingredients**, stop.

## Sort
For each of the **ingredients**, decide which aisle it is in and whether
it is in **have**, what I already have at home:
- item: the ingredient and its amount
- aisle: produce, dairy, meat, bakery, pantry or frozen
- at home: yes or no

## To buy
Keep only the **sort** where at home is no.
Call them **to buy**.

## Show
Show me the **to buy** as a table.
