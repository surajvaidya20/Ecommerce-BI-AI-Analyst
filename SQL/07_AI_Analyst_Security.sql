
-- =====================================================
-- PROJECT: E-commerce Business Intelligence & AI Analyst
-- PURPOSE: Restricted AI Analyst database access
-- =====================================================

-- Run as a PostgreSQL administrator connected
-- to the sales_performance database.

-- Create the restricted role if it does not exist.

DO $$
BEGIN
    IF NOT EXISTS (
        SELECT 1
        FROM pg_roles
        WHERE rolname = 'ai_analyst'
    ) THEN
        CREATE ROLE ai_analyst WITH LOGIN;
    END IF;
END
$$;

-- Set the role password securely using psql:
-- \password ai_analyst
--
-- Never store the actual password in this SQL file.


-- =====================================================
-- DATABASE PERMISSIONS
-- =====================================================

GRANT CONNECT ON DATABASE sales_performance
TO ai_analyst;

GRANT USAGE ON SCHEMA public
TO ai_analyst;

GRANT SELECT ON TABLE public.sales
TO ai_analyst;

REVOKE INSERT, UPDATE, DELETE, TRUNCATE,
REFERENCES, TRIGGER
ON TABLE public.sales
FROM ai_analyst;

REVOKE CREATE ON SCHEMA public
FROM ai_analyst;

ALTER ROLE ai_analyst
SET default_transaction_read_only = on;


-- =====================================================
-- VERIFY TABLE PERMISSIONS
-- =====================================================

SELECT
    has_table_privilege(
        'ai_analyst', 'public.sales', 'SELECT'
    ) AS can_select,

    has_table_privilege(
        'ai_analyst', 'public.sales', 'INSERT'
    ) AS can_insert,

    has_table_privilege(
        'ai_analyst', 'public.sales', 'UPDATE'
    ) AS can_update,

    has_table_privilege(
        'ai_analyst', 'public.sales', 'DELETE'
    ) AS can_delete,

    has_table_privilege(
        'ai_analyst', 'public.sales', 'TRUNCATE'
    ) AS can_truncate;


-- =====================================================
-- VERIFY SCHEMA PERMISSIONS
-- =====================================================

SELECT
    has_schema_privilege(
        'ai_analyst', 'public', 'USAGE'
    ) AS can_use_schema,

    has_schema_privilege(
        'ai_analyst', 'public', 'CREATE'
    ) AS can_create_objects;


-- =====================================================
-- VERIFY ROLE ATTRIBUTES
-- =====================================================

SELECT
    rolname,
    rolsuper,
    rolcreatedb,
    rolcreaterole,
    rolreplication,
    rolbypassrls
FROM pg_roles
WHERE rolname = 'ai_analyst';
