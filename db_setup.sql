-- ============================================
-- FitFridge: Dark Mode — Database Setup Script
-- ============================================
-- Run this script in your MySQL client to create
-- the database, tables, and seed data.

CREATE DATABASE IF NOT EXISTS fitfridge_db;
USE fitfridge_db;

-- ==================
-- Table: Ingredients
-- ==================
CREATE TABLE IF NOT EXISTS Ingredients (
    ingredient_id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL UNIQUE
);

-- ==============
-- Table: Recipes
-- ==============
CREATE TABLE IF NOT EXISTS Recipes (
    recipe_id INT AUTO_INCREMENT PRIMARY KEY,
    title VARCHAR(200) NOT NULL,
    instructions TEXT NOT NULL,
    calories DECIMAL(7,2) DEFAULT 0,
    protein_grams DECIMAL(7,2) DEFAULT 0,
    carb_grams DECIMAL(7,2) DEFAULT 0,
    fiber_grams DECIMAL(7,2) DEFAULT 0
);

-- =====================
-- Table: Recipe_Mapping
-- =====================
CREATE TABLE IF NOT EXISTS Recipe_Mapping (
    recipe_id INT NOT NULL,
    ingredient_id INT NOT NULL,
    quantity VARCHAR(50),
    PRIMARY KEY (recipe_id, ingredient_id),
    FOREIGN KEY (recipe_id) REFERENCES Recipes(recipe_id) ON DELETE CASCADE,
    FOREIGN KEY (ingredient_id) REFERENCES Ingredients(ingredient_id) ON DELETE CASCADE
);

-- ========================
-- Seed Data: Ingredients
-- ========================
INSERT INTO Ingredients (name) VALUES
('Chicken Breast'), ('Broccoli'), ('Spinach'), ('Tomato'), ('Onion'),
('Garlic'), ('Bell Pepper'), ('Mushroom'), ('Carrot'), ('Cucumber'),
('Paneer'), ('Tofu'), ('Eggs'), ('Sweet Potato'), ('Zucchini'),
('Cauliflower'), ('Green Beans'), ('Cabbage'), ('Lemon'), ('Ginger'),
('Rice'), ('Quinoa'), ('Oats'), ('Chickpeas'), ('Lentils'),
('Black Beans'), ('Avocado'), ('Kale'), ('Peas'), ('Corn');

-- ====================
-- Seed Data: Recipes
-- ====================
INSERT INTO Recipes (title, instructions, calories, protein_grams, carb_grams, fiber_grams) VALUES
('Grilled Chicken & Broccoli Bowl',
 '1. Season chicken breast with salt, pepper, and garlic powder.\n2. Grill chicken for 6-7 min per side until cooked through.\n3. Steam broccoli florets for 4-5 minutes.\n4. Slice chicken and serve over steamed broccoli.\n5. Drizzle with olive oil and lemon juice.',
 350.00, 42.00, 12.00, 4.50),

('Spinach & Mushroom Omelette',
 '1. Whisk 3 eggs with salt and pepper.\n2. Sauté sliced mushrooms and spinach in olive oil.\n3. Pour eggs over the veggies in the pan.\n4. Cook on medium heat until set, fold in half.\n5. Serve with a side of sliced tomato.',
 280.00, 24.00, 6.00, 2.00),

('Paneer Tikka Masala',
 '1. Cube paneer and marinate with yogurt, turmeric, chili powder.\n2. Sauté onion, garlic, ginger until golden.\n3. Add chopped tomatoes and cook until soft.\n4. Add bell pepper and paneer cubes.\n5. Simmer for 10 minutes. Garnish with cilantro.',
 420.00, 28.00, 18.00, 3.50),

('Tofu Stir Fry with Vegetables',
 '1. Press and cube tofu, pan-fry until golden.\n2. Stir-fry bell pepper, broccoli, carrot, and mushroom.\n3. Add soy sauce, ginger, and garlic.\n4. Toss tofu back in and cook 2-3 minutes.\n5. Serve over steamed rice or quinoa.',
 310.00, 22.00, 24.00, 5.00),

('Sweet Potato & Black Bean Bowl',
 '1. Dice sweet potato and roast at 400°F for 25 min.\n2. Heat black beans with cumin and chili powder.\n3. Slice avocado and dice tomato.\n4. Assemble bowl with sweet potato, beans, avocado, tomato.\n5. Squeeze fresh lemon on top.',
 380.00, 14.00, 58.00, 12.00),

('Chicken & Quinoa Power Bowl',
 '1. Cook quinoa according to package directions.\n2. Grill seasoned chicken breast and slice.\n3. Sauté spinach and bell pepper.\n4. Assemble bowl: quinoa base, chicken, veggies.\n5. Top with lemon-garlic dressing.',
 450.00, 40.00, 38.00, 6.00),

('Cauliflower Fried Rice',
 '1. Pulse cauliflower in food processor to rice-size pieces.\n2. Sauté garlic, onion, carrot, and peas.\n3. Add cauliflower rice and stir-fry 5-6 minutes.\n4. Push to side, scramble 2 eggs in the pan.\n5. Mix everything together with soy sauce.',
 220.00, 16.00, 18.00, 6.50),

('Lentil & Vegetable Soup',
 '1. Sauté onion, garlic, carrot, and celery.\n2. Add lentils, diced tomato, and vegetable broth.\n3. Add spinach and green beans.\n4. Simmer for 25-30 minutes until lentils are tender.\n5. Season with cumin, salt, and pepper.',
 290.00, 18.00, 42.00, 14.00),

('Egg & Veggie Breakfast Wrap',
 '1. Scramble 2 eggs with salt and pepper.\n2. Sauté bell pepper, onion, and spinach.\n3. Warm a whole wheat tortilla.\n4. Fill with eggs and sautéed veggies.\n5. Roll up and slice in half. Serve with salsa.',
 320.00, 20.00, 28.00, 4.00),

('Grilled Tofu & Kale Salad',
 '1. Marinate tofu in soy sauce, garlic, and ginger.\n2. Grill or pan-fry tofu until crispy.\n3. Massage kale with olive oil and lemon juice.\n4. Dice cucumber and tomato.\n5. Toss everything together. Top with sesame seeds.',
 260.00, 18.00, 16.00, 4.50),

('Chickpea & Spinach Curry',
 '1. Sauté onion, garlic, and ginger until fragrant.\n2. Add diced tomato and cook until soft.\n3. Add chickpeas, turmeric, cumin, and garam masala.\n4. Stir in spinach and simmer 10 minutes.\n5. Serve with rice or naan.',
 340.00, 16.00, 48.00, 10.00),

('Mushroom & Bell Pepper Fajitas',
 '1. Slice mushrooms, bell pepper, and onion.\n2. Sauté with olive oil, chili powder, and cumin.\n3. Cook until veggies are tender and slightly charred.\n4. Warm corn tortillas.\n5. Serve veggies in tortillas with avocado slices.',
 280.00, 10.00, 34.00, 7.00),

('Zucchini Noodle Chicken Alfredo',
 '1. Spiralize zucchini into noodles.\n2. Grill and slice chicken breast.\n3. Make sauce: blend cauliflower, garlic, and nutritional yeast.\n4. Sauté zucchini noodles for 2-3 minutes.\n5. Toss with sauce and top with chicken.',
 320.00, 36.00, 14.00, 3.50),

('High-Protein Oat Bowl',
 '1. Cook oats with water or almond milk.\n2. Stir in a scoop of protein powder.\n3. Scramble 2 eggs on the side.\n4. Top oats with sliced banana and chia seeds.\n5. Serve eggs alongside the oat bowl.',
 410.00, 32.00, 48.00, 6.00),

('Broccoli & Cheese Stuffed Sweet Potato',
 '1. Bake sweet potato at 400°F for 45 minutes.\n2. Steam broccoli florets until tender.\n3. Slice sweet potato open and fluff the inside.\n4. Top with broccoli and shredded cheese.\n5. Return to oven for 5 min to melt cheese.',
 340.00, 14.00, 46.00, 8.00),

('Green Bean & Chicken Stir Fry',
 '1. Slice chicken breast into thin strips.\n2. Stir-fry chicken with garlic and ginger.\n3. Add green beans and carrot, cook 4-5 minutes.\n4. Add soy sauce and a splash of sesame oil.\n5. Serve over steamed rice.',
 370.00, 38.00, 22.00, 4.00),

('Cabbage & Egg Scramble',
 '1. Shred cabbage finely.\n2. Sauté cabbage with onion and garlic.\n3. Push to side of pan, scramble 3 eggs.\n4. Mix everything together.\n5. Season with soy sauce, pepper, and chili flakes.',
 240.00, 18.00, 12.00, 3.50),

('Quinoa Stuffed Bell Peppers',
 '1. Cook quinoa and mix with black beans, corn, and tomato.\n2. Cut bell peppers in half and remove seeds.\n3. Stuff peppers with quinoa mixture.\n4. Bake at 375°F for 25 minutes.\n5. Top with avocado and cilantro.',
 360.00, 16.00, 52.00, 9.00),

('Avocado & Egg Toast Power Plate',
 '1. Toast whole grain bread.\n2. Mash avocado with lemon juice, salt, and pepper.\n3. Spread avocado on toast.\n4. Fry or poach 2 eggs.\n5. Place eggs on top. Sprinkle with chili flakes and sesame seeds.',
 380.00, 20.00, 26.00, 8.00),

('Kale & Lentil Power Salad',
 '1. Cook lentils until tender, drain and cool.\n2. Massage kale with olive oil and lemon.\n3. Dice cucumber, tomato, and carrot.\n4. Toss lentils, kale, and veggies together.\n5. Dress with olive oil, lemon, salt, and pepper.',
 300.00, 20.00, 40.00, 12.00);

-- =============================
-- Seed Data: Recipe_Mapping
-- =============================
-- Recipe 1: Grilled Chicken & Broccoli Bowl
INSERT INTO Recipe_Mapping (recipe_id, ingredient_id, quantity) VALUES
(1, 1, '200g'), (1, 2, '150g'), (1, 6, '2 cloves'), (1, 19, '1/2');

-- Recipe 2: Spinach & Mushroom Omelette
INSERT INTO Recipe_Mapping (recipe_id, ingredient_id, quantity) VALUES
(2, 13, '3 large'), (2, 3, '1 cup'), (2, 8, '100g'), (2, 4, '1 medium');

-- Recipe 3: Paneer Tikka Masala
INSERT INTO Recipe_Mapping (recipe_id, ingredient_id, quantity) VALUES
(3, 11, '200g'), (3, 5, '1 medium'), (3, 6, '3 cloves'), (3, 20, '1 inch'), (3, 4, '2 medium'), (3, 7, '1 medium');

-- Recipe 4: Tofu Stir Fry with Vegetables
INSERT INTO Recipe_Mapping (recipe_id, ingredient_id, quantity) VALUES
(4, 12, '200g'), (4, 7, '1 medium'), (4, 2, '100g'), (4, 9, '1 medium'), (4, 8, '100g'), (4, 6, '2 cloves'), (4, 20, '1 inch');

-- Recipe 5: Sweet Potato & Black Bean Bowl
INSERT INTO Recipe_Mapping (recipe_id, ingredient_id, quantity) VALUES
(5, 14, '1 large'), (5, 26, '1 cup'), (5, 27, '1/2'), (5, 4, '1 medium'), (5, 19, '1/2');

-- Recipe 6: Chicken & Quinoa Power Bowl
INSERT INTO Recipe_Mapping (recipe_id, ingredient_id, quantity) VALUES
(6, 1, '200g'), (6, 22, '1 cup'), (6, 3, '1 cup'), (6, 7, '1 medium'), (6, 19, '1/2'), (6, 6, '2 cloves');

-- Recipe 7: Cauliflower Fried Rice
INSERT INTO Recipe_Mapping (recipe_id, ingredient_id, quantity) VALUES
(7, 16, '1 head'), (7, 6, '3 cloves'), (7, 5, '1 medium'), (7, 9, '1 medium'), (7, 29, '1/2 cup'), (7, 13, '2 large');

-- Recipe 8: Lentil & Vegetable Soup
INSERT INTO Recipe_Mapping (recipe_id, ingredient_id, quantity) VALUES
(8, 25, '1 cup'), (8, 5, '1 medium'), (8, 6, '2 cloves'), (8, 9, '1 medium'), (8, 4, '2 medium'), (8, 3, '1 cup'), (8, 17, '100g');

-- Recipe 9: Egg & Veggie Breakfast Wrap
INSERT INTO Recipe_Mapping (recipe_id, ingredient_id, quantity) VALUES
(9, 13, '2 large'), (9, 7, '1/2'), (9, 5, '1/2'), (9, 3, '1 cup');

-- Recipe 10: Grilled Tofu & Kale Salad
INSERT INTO Recipe_Mapping (recipe_id, ingredient_id, quantity) VALUES
(10, 12, '200g'), (10, 28, '2 cups'), (10, 10, '1 medium'), (10, 4, '1 medium'), (10, 6, '2 cloves'), (10, 20, '1 inch');

-- Recipe 11: Chickpea & Spinach Curry
INSERT INTO Recipe_Mapping (recipe_id, ingredient_id, quantity) VALUES
(11, 24, '1.5 cups'), (11, 3, '2 cups'), (11, 5, '1 medium'), (11, 6, '3 cloves'), (11, 20, '1 inch'), (11, 4, '2 medium');

-- Recipe 12: Mushroom & Bell Pepper Fajitas
INSERT INTO Recipe_Mapping (recipe_id, ingredient_id, quantity) VALUES
(12, 8, '200g'), (12, 7, '2 medium'), (12, 5, '1 medium'), (12, 27, '1/2');

-- Recipe 13: Zucchini Noodle Chicken Alfredo
INSERT INTO Recipe_Mapping (recipe_id, ingredient_id, quantity) VALUES
(13, 15, '2 medium'), (13, 1, '200g'), (13, 16, '100g'), (13, 6, '3 cloves');

-- Recipe 14: High-Protein Oat Bowl
INSERT INTO Recipe_Mapping (recipe_id, ingredient_id, quantity) VALUES
(14, 23, '1 cup'), (14, 13, '2 large');

-- Recipe 15: Broccoli & Cheese Stuffed Sweet Potato
INSERT INTO Recipe_Mapping (recipe_id, ingredient_id, quantity) VALUES
(15, 14, '1 large'), (15, 2, '150g');

-- Recipe 16: Green Bean & Chicken Stir Fry
INSERT INTO Recipe_Mapping (recipe_id, ingredient_id, quantity) VALUES
(16, 1, '200g'), (16, 17, '150g'), (16, 9, '1 medium'), (16, 6, '2 cloves'), (16, 20, '1 inch');

-- Recipe 17: Cabbage & Egg Scramble
INSERT INTO Recipe_Mapping (recipe_id, ingredient_id, quantity) VALUES
(17, 18, '2 cups'), (17, 13, '3 large'), (17, 5, '1 medium'), (17, 6, '2 cloves');

-- Recipe 18: Quinoa Stuffed Bell Peppers
INSERT INTO Recipe_Mapping (recipe_id, ingredient_id, quantity) VALUES
(18, 22, '1 cup'), (18, 26, '1 cup'), (18, 30, '1/2 cup'), (18, 4, '1 medium'), (18, 7, '3 large'), (18, 27, '1/2');

-- Recipe 19: Avocado & Egg Toast Power Plate
INSERT INTO Recipe_Mapping (recipe_id, ingredient_id, quantity) VALUES
(19, 27, '1'), (19, 13, '2 large'), (19, 19, '1/2');

-- Recipe 20: Kale & Lentil Power Salad
INSERT INTO Recipe_Mapping (recipe_id, ingredient_id, quantity) VALUES
(20, 25, '1 cup'), (20, 28, '2 cups'), (20, 10, '1 medium'), (20, 4, '1 medium'), (20, 9, '1 medium'), (20, 19, '1/2');
