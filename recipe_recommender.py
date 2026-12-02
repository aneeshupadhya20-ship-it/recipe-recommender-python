# Recipe Recommender
# Asks the user what ingredient they want to use and gives them a recipe for it

# the ingredient options the user can pick from
options = ["vegetables", "fruits", "bread", "pasta", "chicken"]

# all the recipes that get shown to the user
# the \n's are there to keep the ingredients and steps organized and neat

# vegetable recipe
vegetable1 = ("\n\nVegetable Salad\nIngredients:\n"
              "1 cup chopped romaine lettuce\n1 cup cherry tomatoes, halved\n1 cup cooked chickpeas\n"
              "½ cup shredded carrots\n½ cup chopped avocado\n½ cup cooked brown rice\n"
              "¼ cup shredded cheddar cheese\n¼ cup walnuts, chopped\n3 tbsp olive oil\n"
              "1 tbsp balsamic vinegar\n½ tsp salt\n½ tsp black pepper\n\n"
              "Instructions:\nIn a large bowl, mix lettuce, tomatoes, chickpeas, carrots, avocado, brown rice, and walnuts.\n"
              "Sprinkle shredded cheddar cheese on top.\nIn a small bowl, whisk olive oil, balsamic vinegar, salt, and pepper.\n"
              "Pour over salad and toss gently.\nServe fresh and enjoy!")

# fruit recipe
fruits1 = ("\n\nLoaded Fruit & Nut Smoothie\nIngredients:\n"
           "1 banana\n½ avocado\n½ cup frozen blueberries\n½ cup frozen mango\n"
           "½ cup chopped pineapple\n½ cup chopped strawberries\n1 cup almond milk\n"
           "½ cup full-fat Greek yogurt\n2 tbsp almond butter\n1 tbsp honey\n¼ cup chopped nuts\n\n"
           "Instructions:\nBlend all ingredients until smooth.\nPour into a glass or bowl.\nSprinkle nuts on top.\nEnjoy!")

# bread recipe
bread1 = ("\n\nBread-Based Dish\nIngredients:\n"
          "2 slices thick-cut bread\n1 tbsp butter\n½ avocado, mashed\n½ cup scrambled eggs\n"
          "¼ cup shredded cheese\n¼ cup cooked bacon (optional)\n½ tsp salt\n½ tsp black pepper\n\n"
          "Instructions:\nButter one side of each slice of bread.\nToast in pan until golden.\nSpread avocado.\n"
          "Add eggs, cheese, and bacon.\nSprinkle with salt and pepper.\nTop with second slice.\nServe warm and enjoy!")

# pasta recipe
pasta1 = ("\n\nPasta Dish\nIngredients:\n"
          "2 cups cooked pasta\n½ cup heavy cream\n½ cup parmesan cheese\n½ cup cooked chicken or tofu\n"
          "½ cup sautéed mushrooms\n1 tbsp butter\n½ tsp salt\n½ tsp black pepper\n\n"
          "Instructions:\nCook pasta and drain.\nSauté mushrooms in butter, add chicken or tofu.\n"
          "Add cream, salt, pepper, and cheese.\nToss with pasta and serve warm.")

# chicken recipe
chicken1 = ("\n\nChicken Dish\nIngredients:\n"
            "1 boneless chicken breast\n1 tbsp butter\n½ tsp salt\n½ tsp pepper\n½ tsp paprika\n"
            "½ cup mashed potatoes\n½ cup sautéed vegetables\n¼ cup shredded cheese\n\n"
            "Instructions:\nMelt butter in pan over medium heat.\nSeason chicken and cook 5–6 min per side.\n"
            "Serve with mashed potatoes, veggies, and cheese.")


# function that checks the user picked the ingredient they meant to
def confirmation(ingredient):
    print("\nConfirmation: You chose " + ingredient + ".")
    choice = input("Is this your choice? (yes/no): ")
    if choice == "yes":
        print("Great!\n")
        return ingredient
    else:
        return None


# main function that puts everything together
# it takes the user's input, confirms it, and then prints the matching recipe
def recipe(ingredient, confirmation):
    while True:
        # keep asking until the user picks a valid option
        if ingredient not in options:
            ingredient = input("\nInvalid option. Please choose from: vegetables, fruits, bread, pasta, chicken: ")
            continue

        confirmed = confirmation(ingredient)
        if confirmed:
            # print the recipe and calories for whatever they picked
            if ingredient == options[0]:
                print(vegetable1)
                print("Estimated calories: 600–650 per serving.")
            elif ingredient == options[1]:
                print(fruits1)
                print("Estimated calories: 650–750 per serving.")
            elif ingredient == options[2]:
                print(bread1)
                print("Estimated calories: 650–700 per serving.")
            elif ingredient == options[3]:
                print(pasta1)
                print("Estimated calories: 600–700 per serving.")
            elif ingredient == options[4]:
                print(chicken1)
                print("Estimated calories: 700–800 per serving.")
        else:
            # they said no, so let them pick again
            ingredient = input("Let's try again. Choose from: vegetables, fruits, bread, pasta, chicken: ")
            continue

        # ask if they want another recipe
        play_again = input("\nDo you want to continue? (yes/no): ")
        if play_again == "yes":
            ingredient = input("What ingredient would you like to use next? ")
            continue
        else:
            print("\nThank you for checking out my recipes, I hope you enjoy them!")
            break


# starting message and first question for the user
print("I will supply you with recipes for delicious meals based on the ingredients you want to use.")
ingredient = input("The ingredients available: vegetables, fruits, bread, pasta, chicken.\nWhat ingredient would you want to use in today's meal? ")
# start the program with what the user typed
recipe(ingredient, confirmation)
