-- Major reference: Computer Scripting Techniques with Python (1st ed.), Ch 23 & 24

USE 'expense_tracker';

CREATE TABLE IF NOT EXISTS 'categories' (
    'id' int UNSIGNED NOT NULL AUTO_INCREMENT,
    'name' varchar(50) NOT NULL,
    PRIMARY KEY ('id')
);

CREATE TABLE IF NOT EXISTS 'expenses' (
    'id' int UNSIGNED NOT NULL AUTO_INCREMENT,
    'expense_date' date NOT NULL,
    'category_id' int UNSIGNED NOT NULL,
    'description' varchar(250) NOT NULL,
    'amount' decimal(10,2) NOT NULL,
    PRIMARY KEY ('id')
    INDEX 'index_expense_date' ('expense_date')
);