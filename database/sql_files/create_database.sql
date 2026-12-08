-- Major reference: Computer Scripting Techniques with Python (1st ed.), Ch 23 & 24

CREATE DATABASE IF NOT EXISTS 'expense_tracker'
    DEFAULT CHARACTER SET utf8mb4
    DEFAULT COLLATE utf8mb4_unicode_ci; -- https://dev.mysql.com/doc/refman/9.7/en/charset-database.html

-- https://dev.mysql.com/doc/refman/26.7/en/connection-access.html
CREATE USER IF NOT EXISTS 'expense_tracker_user'@'localhost';
CREATE USER IF NOT EXISTS 'expense_tracker_user'@'127.0.0.1';

-- https://dev.mysql.com/doc/refman/8.4/en/privileges-provided.html
GRANT SELECT, INSERT, UPDATE, DELETE ON 'expense_tracker'.*
    TO 'expense_tracker_user'@'localhost';
GRANT SELECT, INSERT, UPDATE, DELETE ON 'expense_tracker'.*
    TO 'expense_tracker_user'@'127.0.0.1';