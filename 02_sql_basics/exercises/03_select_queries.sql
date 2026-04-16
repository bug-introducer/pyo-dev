-- =============================================================================
-- LEARN: SELECT Queries
-- =============================================================================
-- SELECT retrieves rows from a table.
--
-- Common clauses:
--   SELECT col1, col2     -- choose which columns to return (* = all)
--   FROM table_name       -- which table to query
--   WHERE condition       -- filter rows (runs before GROUP BY)
--   ORDER BY col ASC/DESC -- sort results
--   TOP n                 -- SQL Server: return only first n rows (MySQL: LIMIT n)
--
-- Useful operators in WHERE:
--   =, <>, !=             -- equality / inequality
--   >, <, >=, <=          -- comparison
--   LIKE 'pattern%'       -- pattern match (% = any chars, _ = one char)
--   IN ('a', 'b', 'c')   -- match any value in list
--   BETWEEN x AND y       -- range check (inclusive)
--   IS NULL / IS NOT NULL -- check for NULL
--   AND, OR, NOT          -- combine conditions
-- =============================================================================

-- =============================================================================
-- TODO 1: Select all columns from all tasks.
-- HINT: SELECT * FROM tasks;
-- =============================================================================

-- YOUR SQL HERE


-- =============================================================================
-- TODO 2: Select only the title and status of all tasks,
--         ordered by status alphabetically.
-- HINT: SELECT title, status FROM tasks ORDER BY status ASC;
-- =============================================================================

-- YOUR SQL HERE


-- =============================================================================
-- TODO 3: Find all tasks with status = 'TODO'.
--         Return: title, priority, assignee_id
-- HINT: SELECT title, priority, assignee_id FROM tasks WHERE status = 'TODO';
-- =============================================================================

-- YOUR SQL HERE


-- =============================================================================
-- TODO 4: Find all tasks assigned to user id 1 (alice).
--         Return: title, status, priority
--         Order by priority descending.
-- HINT: WHERE assignee_id = 1
-- =============================================================================

-- YOUR SQL HERE


-- =============================================================================
-- TODO 5: Find all HIGH or CRITICAL priority tasks.
--         Use the IN operator.
--         Return: title, priority, status
-- HINT: WHERE priority IN ('HIGH', 'CRITICAL')
-- =============================================================================

-- YOUR SQL HERE


-- =============================================================================
-- TODO 6: Search for tasks whose title contains the word "auth" (case-insensitive).
--         Return: title, status
-- HINT: WHERE title LIKE '%auth%'
--       (In SQL Server, LIKE is case-insensitive by default)
-- =============================================================================

-- YOUR SQL HERE


-- =============================================================================
-- TODO 7: Find all tasks that are NOT yet done (status <> 'DONE').
--         Return: title, status, priority
--         Order by: priority DESC, title ASC
-- HINT: WHERE status <> 'DONE'  OR  WHERE status != 'DONE'
-- =============================================================================

-- YOUR SQL HERE


-- =============================================================================
-- TODO 8: Use column aliases to rename output columns.
--         Select all tasks, rename:
--           title    → "Task Title"
--           status   → "Current Status"
--           priority → "Priority Level"
-- HINT: SELECT title AS "Task Title", status AS "Current Status", priority AS "Priority Level"
--       FROM tasks;
-- =============================================================================

-- YOUR SQL HERE


-- =============================================================================
-- TODO 9: Find tasks that are unassigned (assignee_id IS NULL).
--         Return: title, priority, status
-- HINT: WHERE assignee_id IS NULL
-- =============================================================================

-- YOUR SQL HERE


-- =============================================================================
-- TODO 10 (Bonus): Find the 3 most recently created tasks.
--          Return: title, created_at
--          SQL Server: use TOP 3 in the SELECT clause
-- HINT: SELECT TOP 3 title, created_at FROM tasks ORDER BY created_at DESC;
-- =============================================================================

-- YOUR SQL HERE
