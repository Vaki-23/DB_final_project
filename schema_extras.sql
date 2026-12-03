USE godfather_wiki;

DROP VIEW IF EXISTS character_family_view;
CREATE VIEW character_family_view AS
SELECT
    c.character_id,
    c.full_name,
    c.role_title,
    c.alive_or_deceased,
    f.name AS family_name
FROM characters c
JOIN families f ON c.family_id = f.family_id;

DROP PROCEDURE IF EXISTS get_quotes_by_name;
DELIMITER //
CREATE PROCEDURE get_quotes_by_name(IN char_name VARCHAR(120))
BEGIN
    SELECT
        c.full_name,
        q.quote_text
    FROM quotes q
    JOIN characters c ON q.character_id = c.character_id
    WHERE c.full_name = char_name;
END //
DELIMITER ;