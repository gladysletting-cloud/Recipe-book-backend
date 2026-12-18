import json

from app.database import SessionLocal
from app.models.recipe import Recipe, RecipeIngredient


recipes = [
    # ==================== BREAKFAST ====================
    {
        "title": "Fluffy Pancakes",
        "description": "Soft homemade pancakes served with honey.",
        "category": "Breakfast",
        "servings": 4,
        "ingredients": [
            ("Flour", 2, "cups"), ("Milk", 1, "cup"),
            ("Eggs", 2, "pieces"), ("Sugar", 3, "tbsp"),
            ("Baking powder", 2, "tsp"), ("Butter", 2, "tbsp")
        ],
        "steps": [
            "Mix flour, sugar and baking powder.",
            "Add milk and eggs.",
            "Mix until smooth.",
            "Heat a lightly greased pan.",
            "Pour in some batter.",
            "Flip when bubbles appear and cook the other side."
        ]
    },
    {
        "title": "Spanish Omelette",
        "description": "Egg omelette cooked with potatoes and onions.",
        "category": "Breakfast",
        "servings": 2,
        "ingredients": [
            ("Eggs", 4, "pieces"), ("Potatoes", 2, "pieces"),
            ("Onion", 1, "piece"), ("Cooking oil", 2, "tbsp"),
            ("Salt", 1, "tsp")
        ],
        "steps": [
            "Peel and slice potatoes.",
            "Fry potatoes and onions until soft.",
            "Beat eggs with salt.",
            "Pour eggs over the potatoes.",
            "Cook until set and serve."
        ]
    },
    {
        "title": "French Toast",
        "description": "Bread dipped in a sweet egg mixture and fried.",
        "category": "Breakfast",
        "servings": 2,
        "ingredients": [
            ("Bread slices", 4, "pieces"), ("Eggs", 2, "pieces"),
            ("Milk", 0.5, "cup"), ("Sugar", 2, "tbsp"),
            ("Cinnamon", 0.5, "tsp"), ("Butter", 2, "tbsp")
        ],
        "steps": [
            "Beat eggs, milk, sugar and cinnamon.",
            "Dip bread slices into the mixture.",
            "Heat butter in a pan.",
            "Fry bread on both sides until golden.",
            "Serve warm."
        ]
    },
    {
        "title": "Boiled Eggs and Toast",
        "description": "Boiled eggs served with toasted bread.",
        "category": "Breakfast",
        "servings": 2,
        "ingredients": [
            ("Eggs", 4, "pieces"), ("Bread slices", 4, "pieces"),
            ("Butter", 2, "tbsp"), ("Salt", 0.5, "tsp")
        ],
        "steps": [
            "Place eggs in a saucepan with water.",
            "Boil for 8 to 10 minutes.",
            "Toast the bread.",
            "Peel the eggs and add salt.",
            "Serve with buttered toast."
        ]
    },
    {
        "title": "Sausage and Eggs",
        "description": "Fried sausages served with scrambled eggs.",
        "category": "Breakfast",
        "servings": 2,
        "ingredients": [
            ("Sausages", 4, "pieces"), ("Eggs", 3, "pieces"),
            ("Milk", 2, "tbsp"), ("Cooking oil", 1, "tbsp"),
            ("Salt", 0.5, "tsp")
        ],
        "steps": [
            "Fry sausages until fully cooked.",
            "Beat eggs with milk and salt.",
            "Pour eggs into a lightly greased pan.",
            "Stir gently until scrambled.",
            "Serve with sausages."
        ]
    },
    {
        "title": "Banana Oatmeal",
        "description": "Warm oatmeal topped with fresh bananas.",
        "category": "Breakfast",
        "servings": 2,
        "ingredients": [
            ("Oats", 1, "cup"), ("Milk", 2, "cups"),
            ("Bananas", 2, "pieces"), ("Honey", 2, "tbsp"),
            ("Cinnamon", 0.5, "tsp")
        ],
        "steps": [
            "Add oats and milk to a saucepan.",
            "Cook over medium heat while stirring.",
            "Slice the bananas.",
            "Add cinnamon and honey.",
            "Top with bananas and serve."
        ]
    },
    {
        "title": "Breakfast Burrito",
        "description": "Tortilla wraps filled with eggs, vegetables and cheese.",
        "category": "Breakfast",
        "servings": 2,
        "ingredients": [
            ("Tortilla wraps", 2, "pieces"), ("Eggs", 3, "pieces"),
            ("Tomatoes", 1, "piece"), ("Onion", 0.5, "piece"),
            ("Cheese", 0.5, "cup"), ("Cooking oil", 1, "tbsp")
        ],
        "steps": [
            "Chop tomatoes and onions.",
            "Fry vegetables in cooking oil.",
            "Add beaten eggs and scramble.",
            "Add cheese and allow it to melt.",
            "Fill tortilla wraps with the mixture.",
            "Fold and serve."
        ]
    },
    {
        "title": "Sweet Potato Breakfast",
        "description": "Boiled sweet potatoes served with eggs.",
        "category": "Breakfast",
        "servings": 2,
        "ingredients": [
            ("Sweet potatoes", 2, "pieces"), ("Eggs", 3, "pieces"),
            ("Salt", 0.5, "tsp"), ("Cooking oil", 1, "tbsp")
        ],
        "steps": [
            "Peel and wash sweet potatoes.",
            "Boil until soft.",
            "Boil or fry the eggs.",
            "Add a little salt.",
            "Serve the sweet potatoes with eggs."
        ]
    },

    # ==================== LUNCH ====================
    {
        "title": "Beef Pilau",
        "description": "Kenyan spiced rice cooked with beef.",
        "category": "Lunch",
        "servings": 4,
        "ingredients": [
            ("Beef", 500, "g"), ("Rice", 2, "cups"),
            ("Onion", 1, "piece"), ("Potatoes", 2, "pieces"),
            ("Pilau masala", 2, "tsp"), ("Garlic", 3, "cloves"),
            ("Cooking oil", 3, "tbsp"), ("Water", 4, "cups")
        ],
        "steps": [
            "Boil the beef until tender.",
            "Fry onions, garlic and pilau masala.",
            "Add potatoes and cooked beef.",
            "Add rice and water.",
            "Cover and cook until the rice is ready."
        ]
    },
    {
        "title": "Chicken Curry",
        "description": "Chicken cooked in a rich tomato curry sauce.",
        "category": "Lunch",
        "servings": 4,
        "ingredients": [
            ("Chicken", 500, "g"), ("Tomatoes", 3, "pieces"),
            ("Onion", 1, "piece"), ("Coconut milk", 1, "cup"),
            ("Curry powder", 2, "tsp"), ("Garlic", 2, "cloves"),
            ("Cooking oil", 2, "tbsp")
        ],
        "steps": [
            "Cut chicken into pieces.",
            "Fry onions and garlic.",
            "Add tomatoes and curry powder.",
            "Add chicken and cook until tender.",
            "Pour in coconut milk and simmer.",
            "Serve with rice."
        ]
    },
    {
        "title": "Beef Spaghetti",
        "description": "Spaghetti served with seasoned minced beef sauce.",
        "category": "Lunch",
        "servings": 4,
        "ingredients": [
            ("Spaghetti", 400, "g"), ("Minced beef", 300, "g"),
            ("Tomatoes", 3, "pieces"), ("Onion", 1, "piece"),
            ("Tomato paste", 2, "tbsp"), ("Cooking oil", 2, "tbsp")
        ],
        "steps": [
            "Boil spaghetti until tender.",
            "Fry onions in cooking oil.",
            "Add minced beef and cook.",
            "Add tomatoes and tomato paste.",
            "Simmer until the sauce thickens.",
            "Serve the sauce over spaghetti."
        ]
    },
    {
        "title": "Vegetable Fried Rice",
        "description": "Rice stir-fried with fresh vegetables.",
        "category": "Lunch",
        "servings": 3,
        "ingredients": [
            ("Cooked rice", 3, "cups"), ("Carrots", 2, "pieces"),
            ("Green peas", 1, "cup"), ("Onion", 1, "piece"),
            ("Eggs", 2, "pieces"), ("Cooking oil", 2, "tbsp")
        ],
        "steps": [
            "Chop the vegetables.",
            "Fry onions and carrots.",
            "Add peas and cook briefly.",
            "Add beaten eggs and scramble.",
            "Add cooked rice and mix well.",
            "Cook for a few minutes and serve."
        ]
    },
    {
        "title": "Kenyan Beef Stew",
        "description": "Traditional beef stew with vegetables.",
        "category": "Lunch",
        "servings": 4,
        "ingredients": [
            ("Beef", 500, "g"), ("Tomatoes", 3, "pieces"),
            ("Onion", 1, "piece"), ("Carrots", 2, "pieces"),
            ("Potatoes", 3, "pieces"), ("Cooking oil", 2, "tbsp"),
            ("Water", 2, "cups")
        ],
        "steps": [
            "Boil beef until tender.",
            "Fry onions in cooking oil.",
            "Add tomatoes and cook until soft.",
            "Add beef, carrots and potatoes.",
            "Add water and simmer until vegetables are cooked.",
            "Serve with rice or ugali."
        ]
    },
    {
        "title": "Chicken Wraps",
        "description": "Soft wraps filled with seasoned chicken and vegetables.",
        "category": "Lunch",
        "servings": 4,
        "ingredients": [
            ("Chicken breast", 400, "g"), ("Tortilla wraps", 4, "pieces"),
            ("Lettuce", 1, "cup"), ("Tomatoes", 2, "pieces"),
            ("Mayonnaise", 4, "tbsp"), ("Cooking oil", 2, "tbsp")
        ],
        "steps": [
            "Cut chicken into strips.",
            "Season and fry until fully cooked.",
            "Chop lettuce and tomatoes.",
            "Spread mayonnaise on each wrap.",
            "Add chicken and vegetables.",
            "Roll the wraps and serve."
        ]
    },
    {
        "title": "Kenyan Githeri",
        "description": "A traditional mixture of maize and beans.",
        "category": "Lunch",
        "servings": 4,
        "ingredients": [
            ("Boiled maize", 2, "cups"), ("Boiled beans", 2, "cups"),
            ("Potatoes", 2, "pieces"), ("Tomatoes", 2, "pieces"),
            ("Onion", 1, "piece"), ("Cooking oil", 2, "tbsp")
        ],
        "steps": [
            "Heat cooking oil in a sufuria.",
            "Fry onions until soft.",
            "Add tomatoes and cook.",
            "Add potatoes, maize and beans.",
            "Add a little water and simmer.",
            "Cook until the potatoes are tender."
        ]
    },
    {
        "title": "Homemade Beef Burgers",
        "description": "Juicy homemade beef burgers with fresh toppings.",
        "category": "Lunch",
        "servings": 4,
        "ingredients": [
            ("Minced beef", 500, "g"), ("Burger buns", 4, "pieces"),
            ("Onion", 1, "piece"), ("Lettuce", 4, "leaves"),
            ("Tomatoes", 2, "pieces"), ("Cheese slices", 4, "pieces"),
            ("Cooking oil", 2, "tbsp")
        ],
        "steps": [
            "Season minced beef and shape into patties.",
            "Fry or grill patties until fully cooked.",
            "Toast the burger buns.",
            "Add lettuce and tomato slices.",
            "Place the beef patty and cheese inside.",
            "Serve with your favourite sauce."
        ]
    },

    # ==================== DINNER ====================
    {
        "title": "Grilled Chicken",
        "description": "Seasoned chicken grilled until golden and juicy.",
        "category": "Dinner",
        "servings": 4,
        "ingredients": [
            ("Chicken pieces", 1, "kg"), ("Garlic", 3, "cloves"),
            ("Lemon juice", 2, "tbsp"), ("Paprika", 1, "tsp"),
            ("Cooking oil", 2, "tbsp"), ("Salt", 1, "tsp")
        ],
        "steps": [
            "Mix garlic, lemon juice, paprika, oil and salt.",
            "Coat the chicken with the mixture.",
            "Leave to marinate for 30 minutes.",
            "Grill until fully cooked.",
            "Serve with vegetables or potatoes."
        ]
    },
    {
        "title": "Beef Stir Fry",
        "description": "Beef strips cooked with colourful vegetables.",
        "category": "Dinner",
        "servings": 3,
        "ingredients": [
            ("Beef strips", 400, "g"), ("Bell pepper", 2, "pieces"),
            ("Carrot", 1, "piece"), ("Onion", 1, "piece"),
            ("Soy sauce", 2, "tbsp"), ("Cooking oil", 2, "tbsp")
        ],
        "steps": [
            "Cut beef and vegetables into strips.",
            "Heat oil in a pan.",
            "Cook beef until browned.",
            "Add onions, carrots and peppers.",
            "Add soy sauce and stir.",
            "Cook until vegetables are tender."
        ]
    },
    {
        "title": "Baked Fish",
        "description": "Fish baked with lemon and simple seasoning.",
        "category": "Dinner",
        "servings": 2,
        "ingredients": [
            ("Fish fillets", 2, "pieces"), ("Lemon", 1, "piece"),
            ("Garlic", 2, "cloves"), ("Cooking oil", 2, "tbsp"),
            ("Black pepper", 1, "tsp"), ("Salt", 1, "tsp")
        ],
        "steps": [
            "Preheat oven to 180 degrees Celsius.",
            "Place fish in a baking dish.",
            "Add garlic, lemon juice, oil, salt and pepper.",
            "Bake for 20 to 25 minutes or until cooked through.",
            "Serve with vegetables."
        ]
    },
    {
        "title": "Beef Meatballs",
        "description": "Homemade beef meatballs in tomato sauce.",
        "category": "Dinner",
        "servings": 4,
        "ingredients": [
            ("Minced beef", 500, "g"), ("Breadcrumbs", 1, "cup"),
            ("Egg", 1, "piece"), ("Onion", 1, "piece"),
            ("Tomato sauce", 2, "cups"), ("Cooking oil", 2, "tbsp")
        ],
        "steps": [
            "Mix beef, breadcrumbs, egg and chopped onion.",
            "Shape into small balls.",
            "Fry until browned.",
            "Add tomato sauce.",
            "Simmer until meatballs are fully cooked.",
            "Serve with rice or spaghetti."
        ]
    },
    {
        "title": "Chicken Biryani",
        "description": "Spiced rice cooked with tender chicken.",
        "category": "Dinner",
        "servings": 4,
        "ingredients": [
            ("Chicken", 500, "g"), ("Rice", 2, "cups"),
            ("Yoghurt", 1, "cup"), ("Onion", 2, "pieces"),
            ("Tomatoes", 2, "pieces"), ("Biryani masala", 2, "tbsp"),
            ("Cooking oil", 3, "tbsp")
        ],
        "steps": [
            "Marinate chicken with yoghurt and biryani masala.",
            "Fry onions until golden.",
            "Add tomatoes and chicken.",
            "Cook until chicken is nearly tender.",
            "Add washed rice and water.",
            "Cover and cook until the rice is ready."
        ]
    },
    {
        "title": "Creamy Mushroom Pasta",
        "description": "Pasta tossed in a creamy mushroom sauce.",
        "category": "Dinner",
        "servings": 3,
        "ingredients": [
            ("Pasta", 300, "g"), ("Mushrooms", 200, "g"),
            ("Fresh cream", 1, "cup"), ("Garlic", 2, "cloves"),
            ("Onion", 1, "piece"), ("Butter", 2, "tbsp")
        ],
        "steps": [
            "Boil pasta until tender.",
            "Melt butter in a pan.",
            "Fry onions, garlic and mushrooms.",
            "Add fresh cream.",
            "Simmer until the sauce thickens.",
            "Mix in pasta and serve."
        ]
    },
    {
        "title": "Coconut Bean Stew",
        "description": "Beans simmered in a creamy coconut sauce.",
        "category": "Dinner",
        "servings": 4,
        "ingredients": [
            ("Boiled beans", 3, "cups"), ("Coconut milk", 1, "cup"),
            ("Tomatoes", 2, "pieces"), ("Onion", 1, "piece"),
            ("Garlic", 2, "cloves"), ("Cooking oil", 2, "tbsp")
        ],
        "steps": [
            "Fry onions and garlic.",
            "Add tomatoes and cook until soft.",
            "Add boiled beans.",
            "Pour in coconut milk.",
            "Simmer for 15 minutes.",
            "Serve with rice or chapati."
        ]
    },
    {
        "title": "Shepherd's Pie",
        "description": "Minced meat topped with creamy mashed potatoes.",
        "category": "Dinner",
        "servings": 4,
        "ingredients": [
            ("Minced beef", 400, "g"), ("Potatoes", 5, "pieces"),
            ("Carrots", 2, "pieces"), ("Onion", 1, "piece"),
            ("Milk", 1, "cup"), ("Butter", 2, "tbsp")
        ],
        "steps": [
            "Boil potatoes until soft.",
            "Mash potatoes with butter and milk.",
            "Cook minced beef with onions and carrots.",
            "Place beef mixture in a baking dish.",
            "Spread mashed potatoes on top.",
            "Bake at 180 degrees Celsius until golden."
        ]
    },

    # ==================== DESSERT ====================
    {
        "title": "Chocolate Cake",
        "description": "Soft homemade chocolate cake.",
        "category": "Dessert",
        "servings": 8,
        "ingredients": [
            ("Flour", 2, "cups"), ("Sugar", 1, "cup"),
            ("Cocoa powder", 0.5, "cup"), ("Eggs", 2, "pieces"),
            ("Milk", 1, "cup"), ("Baking powder", 2, "tsp"),
            ("Cooking oil", 0.5, "cup")
        ],
        "steps": [
            "Preheat oven to 180 degrees Celsius.",
            "Mix flour, sugar, cocoa and baking powder.",
            "Add eggs, milk and oil.",
            "Mix until smooth.",
            "Pour into a greased cake tin.",
            "Bake for 30 to 35 minutes."
        ]
    },
    {
        "title": "Banana Pancakes",
        "description": "Fluffy pancakes made with ripe bananas.",
        "category": "Dessert",
        "servings": 3,
        "ingredients": [
            ("Bananas", 2, "pieces"), ("Flour", 1, "cup"),
            ("Eggs", 2, "pieces"), ("Milk", 0.5, "cup"),
            ("Sugar", 2, "tbsp"), ("Baking powder", 1, "tsp")
        ],
        "steps": [
            "Mash the bananas.",
            "Mix with eggs and milk.",
            "Add flour, sugar and baking powder.",
            "Mix until smooth.",
            "Cook small portions in a greased pan.",
            "Flip and cook both sides."
        ]
    },
    {
        "title": "Vanilla Cupcakes",
        "description": "Soft vanilla cupcakes perfect for dessert.",
        "category": "Dessert",
        "servings": 12,
        "ingredients": [
            ("Flour", 2, "cups"), ("Sugar", 1, "cup"),
            ("Butter", 0.5, "cup"), ("Eggs", 2, "pieces"),
            ("Milk", 0.5, "cup"), ("Vanilla essence", 2, "tsp"),
            ("Baking powder", 2, "tsp")
        ],
        "steps": [
            "Preheat oven to 180 degrees Celsius.",
            "Cream butter and sugar together.",
            "Add eggs and vanilla.",
            "Add flour, baking powder and milk.",
            "Pour into cupcake cases.",
            "Bake for 18 to 20 minutes."
        ]
    },
    {
        "title": "Rice Pudding",
        "description": "Creamy sweet rice pudding with cinnamon.",
        "category": "Dessert",
        "servings": 4,
        "ingredients": [
            ("Rice", 1, "cup"), ("Milk", 4, "cups"),
            ("Sugar", 0.5, "cup"), ("Cinnamon", 1, "tsp"),
            ("Vanilla essence", 1, "tsp")
        ],
        "steps": [
            "Wash rice.",
            "Add rice and milk to a sufuria.",
            "Cook on low heat while stirring.",
            "Add sugar and cinnamon.",
            "Continue cooking until creamy.",
            "Add vanilla and serve."
        ]
    },
    {
        "title": "Chocolate Brownies",
        "description": "Rich and soft chocolate brownies.",
        "category": "Dessert",
        "servings": 8,
        "ingredients": [
            ("Flour", 1, "cup"), ("Cocoa powder", 0.5, "cup"),
            ("Sugar", 1, "cup"), ("Butter", 0.5, "cup"),
            ("Eggs", 2, "pieces"), ("Vanilla essence", 1, "tsp")
        ],
        "steps": [
            "Preheat oven to 180 degrees Celsius.",
            "Melt butter.",
            "Mix butter and sugar.",
            "Add eggs and vanilla.",
            "Add flour and cocoa powder.",
            "Bake for 20 to 25 minutes."
        ]
    },
    {
        "title": "Fresh Fruit Salad",
        "description": "A refreshing mixture of fresh seasonal fruits.",
        "category": "Dessert",
        "servings": 4,
        "ingredients": [
            ("Bananas", 2, "pieces"), ("Apples", 2, "pieces"),
            ("Mangoes", 2, "pieces"), ("Pineapple", 1, "cup"),
            ("Orange juice", 0.5, "cup")
        ],
        "steps": [
            "Wash all fruits.",
            "Peel and chop fruits into small pieces.",
            "Place fruits in a large bowl.",
            "Pour orange juice over the fruits.",
            "Mix gently and refrigerate.",
            "Serve chilled."
        ]
    },
    {
        "title": "Homemade Vanilla Ice Cream",
        "description": "Creamy homemade vanilla ice cream.",
        "category": "Dessert",
        "servings": 6,
        "ingredients": [
            ("Fresh cream", 2, "cups"),
            ("Condensed milk", 1, "cup"),
            ("Vanilla essence", 2, "tsp")
        ],
        "steps": [
            "Whip fresh cream until thick.",
            "Add condensed milk.",
            "Add vanilla essence.",
            "Mix gently.",
            "Pour into a freezer container.",
            "Freeze for at least 6 hours."
        ]
    },
    {
        "title": "Lemon Cake",
        "description": "Light cake with a fresh lemon flavour.",
        "category": "Dessert",
        "servings": 8,
        "ingredients": [
            ("Flour", 2, "cups"), ("Sugar", 1, "cup"),
            ("Butter", 0.5, "cup"), ("Eggs", 2, "pieces"),
            ("Milk", 0.5, "cup"), ("Lemon juice", 2, "tbsp"),
            ("Baking powder", 2, "tsp")
        ],
        "steps": [
            "Preheat oven to 180 degrees Celsius.",
            "Cream butter and sugar.",
            "Add eggs and lemon juice.",
            "Add flour, baking powder and milk.",
            "Pour into a greased cake tin.",
            "Bake for 30 to 35 minutes."
        ]
    },

    # ==================== SNACKS ====================
    {
        "title": "Beef Samosas",
        "description": "Crispy pastry filled with seasoned minced beef.",
        "category": "Snacks",
        "servings": 12,
        "ingredients": [
            ("Minced beef", 300, "g"), ("Samosa wrappers", 12, "pieces"),
            ("Onion", 1, "piece"), ("Cooking oil", 2, "tbsp"),
            ("Salt", 1, "tsp")
        ],
        "steps": [
            "Fry onions and minced beef until cooked.",
            "Allow the filling to cool.",
            "Fill samosa wrappers with the beef.",
            "Fold and seal the edges.",
            "Fry until golden and crispy."
        ]
    },
    {
        "title": "Homemade Butter Popcorn",
        "description": "Fresh popcorn coated with melted butter.",
        "category": "Snacks",
        "servings": 3,
        "ingredients": [
            ("Popcorn kernels", 0.5, "cup"), ("Butter", 2, "tbsp"),
            ("Salt", 0.5, "tsp"), ("Cooking oil", 2, "tbsp")
        ],
        "steps": [
            "Heat oil in a sufuria.",
            "Add popcorn kernels and cover.",
            "Shake occasionally until popping slows.",
            "Melt butter separately.",
            "Pour butter over popcorn.",
            "Add salt and mix."
        ]
    },
    {
        "title": "Crispy Potato Wedges",
        "description": "Seasoned potato wedges baked until crispy.",
        "category": "Snacks",
        "servings": 4,
        "ingredients": [
            ("Potatoes", 5, "pieces"), ("Cooking oil", 2, "tbsp"),
            ("Paprika", 1, "tsp"), ("Garlic powder", 1, "tsp"),
            ("Salt", 1, "tsp")
        ],
        "steps": [
            "Wash potatoes and cut into wedges.",
            "Mix with oil and seasonings.",
            "Arrange on a baking tray.",
            "Bake at 200 degrees Celsius for 30 to 40 minutes.",
            "Turn halfway through cooking."
        ]
    },
    {
        "title": "Homemade Chicken Nuggets",
        "description": "Crispy chicken nuggets made at home.",
        "category": "Snacks",
        "servings": 4,
        "ingredients": [
            ("Chicken breast", 400, "g"), ("Flour", 1, "cup"),
            ("Eggs", 2, "pieces"), ("Breadcrumbs", 1, "cup"),
            ("Salt", 1, "tsp"), ("Cooking oil", 2, "tbsp")
        ],
        "steps": [
            "Cut chicken into small pieces.",
            "Season with salt.",
            "Coat each piece in flour.",
            "Dip in beaten eggs.",
            "Coat with breadcrumbs.",
            "Fry or air-fry until fully cooked."
        ]
    },
    {
        "title": "Banana Muffins",
        "description": "Soft muffins made with ripe bananas.",
        "category": "Snacks",
        "servings": 8,
        "ingredients": [
            ("Bananas", 3, "pieces"), ("Flour", 2, "cups"),
            ("Sugar", 0.5, "cup"), ("Egg", 1, "piece"),
            ("Milk", 0.5, "cup"), ("Baking powder", 2, "tsp"),
            ("Cooking oil", 0.25, "cup")
        ],
        "steps": [
            "Preheat oven to 180 degrees Celsius.",
            "Mash bananas.",
            "Add egg, milk and oil.",
            "Mix in flour, sugar and baking powder.",
            "Pour into muffin cases.",
            "Bake for 20 to 25 minutes."
        ]
    },
    {
        "title": "Cheese Toasties",
        "description": "Crispy toasted bread filled with melted cheese.",
        "category": "Snacks",
        "servings": 2,
        "ingredients": [
            ("Bread slices", 4, "pieces"), ("Cheese", 4, "slices"),
            ("Butter", 2, "tbsp"), ("Tomatoes", 1, "piece")
        ],
        "steps": [
            "Butter one side of each bread slice.",
            "Place cheese and tomato between two slices.",
            "Heat a pan.",
            "Toast both sides until golden.",
            "Cook until the cheese melts.",
            "Cut and serve."
        ]
    },
    {
        "title": "Kenyan Mandazi",
        "description": "Soft homemade East African fried dough.",
        "category": "Snacks",
        "servings": 8,
        "ingredients": [
            ("Flour", 3, "cups"), ("Sugar", 0.5, "cup"),
            ("Milk", 1, "cup"), ("Egg", 1, "piece"),
            ("Baking powder", 2, "tsp"), ("Cooking oil", 2, "cups")
        ],
        "steps": [
            "Mix flour, sugar and baking powder.",
            "Add milk and egg.",
            "Knead into a soft dough.",
            "Let the dough rest for 20 minutes.",
            "Roll out and cut into triangles.",
            "Fry until golden brown."
        ]
    },
    {
        "title": "Vegetable Spring Rolls",
        "description": "Crispy rolls filled with fresh vegetables.",
        "category": "Snacks",
        "servings": 8,
        "ingredients": [
            ("Spring roll wrappers", 8, "pieces"),
            ("Cabbage", 1, "cup"), ("Carrot", 1, "piece"),
            ("Onion", 1, "piece"), ("Cooking oil", 2, "tbsp"),
            ("Soy sauce", 1, "tbsp")
        ],
        "steps": [
            "Shred cabbage and carrots.",
            "Fry onions and vegetables briefly.",
            "Add soy sauce and mix.",
            "Allow the filling to cool.",
            "Fill and roll the wrappers.",
            "Fry until crispy and golden."
        ]
    }
]


def seed_recipes():
    db = SessionLocal()

    added = 0
    skipped = 0

    try:
        for item in recipes:
            existing = db.query(Recipe).filter(
                Recipe.title.ilike(item["title"])
            ).first()

            if existing:
                print(f"Already exists: {item['title']}")
                skipped += 1
                continue

            recipe = Recipe(
                title=item["title"],
                description=item["description"],
                category=item["category"],
                servings=item["servings"],
                status="approved",
                steps_json=json.dumps(item["steps"])
            )

            for name, quantity, unit in item["ingredients"]:
                recipe.ingredients.append(
                    RecipeIngredient(
                        name=name,
                        quantity=quantity,
                        unit=unit
                    )
                )

            db.add(recipe)
            added += 1

        db.commit()

        print("\nRecipe seeding completed!")
        print(f"Recipes added: {added}")
        print(f"Recipes skipped: {skipped}")

    except Exception as error:
        db.rollback()
        print("Something went wrong:", error)

    finally:
        db.close()


if __name__ == "__main__":
    seed_recipes()