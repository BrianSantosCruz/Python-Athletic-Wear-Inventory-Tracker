# Athletic Wear Inventory Tracker

This is an inventory tracker made for a manager and their sporting goods store.

# Business Scenario

Hello, Jordan. This is the finalized application for the sporting goods store's inventory. It allows for you to check what products are in stock, if the quantity of the product is low, and the category it falls under. It is made to be efficient for you to check when someone is at the counter and you need the answer immediately. With this application, you don't have to search throughout the inventory and delay a customer's purchase. Instead, the application will do it for you and ensure that business will maintain efficient and reliable for you and customers alike.

# What It Does

The script of this application reads the transaction file line by line, and satisfies the ADD, DELETE, and SEARCH requests. It also provides a summary of what is currently available and what is running low throughout the entire file.

# Findings

My test runs showed that there were a total of 23 lines skipped, whether it be due to blank lines (no data in a line), invalid formatting (such as periods to split data instead of commas), invalid quantities (such as text instead of numbers), impossible REMOVE requests (a REMOVE command attempted to get rid of a product that was not found in the inventory). Any product with less than 10 available were listed as low in stock, such as yoga mats (9 remaining), soccer balls (2 remaining), and basketballs (6 remaining).

# Key Decisions

My **AthleticWear** class stored the attributes **product_name**, **stock**, and **category**. These three were selected because they satisfy your request - they provide basic information that is needed at the cash register - the name of the product, the amount that is available, and the category that it is stored under to make labeling easier. My main assumption was that low stock is under 10 products. After all of the ADD and REMOVE commands, there were 2 low stock items - athletic shorts (0 remaining) and ankle braces (1 remaining).

# How To Run It

In order to run the application, use this:
```
python3 analysis/inventory.py
```

# Reflection
- I learned that in datafiles, there are many more edge-cases present, and analyzing the datafile before the project is a lot more important than I had thought.
- I would try to use O(1) in the future to be more efficient with the way my application scans through the entire datafile. In this application, O(n) goes through and checks every single object in AthleticWear - which was a total of 430 lines in order to find one specific object. However, real datasets will be much bigger and complex. Using O(1) would allow me to potentially speed up the searches, as opposed to the way O(n) goes through every single object.
