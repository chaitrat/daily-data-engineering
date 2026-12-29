CREATE TABLE visits (visit_id INTEGER, gym VARCHAR, member_id INTEGER);
INSERT INTO visits VALUES
    (301, 'Eastside', 11),
    (302, 'Eastside', 11),
    (303, 'Eastside', 11),       -- member 11 came three times
    (304, 'Eastside', 12),
    (305, 'Eastside', NULL),     -- a day pass: a real visit, but no member
    (306, 'Riverside', 11),      -- member 11 uses both gyms
    (307, 'Riverside', 13),
    (308, 'Riverside', NULL),
    (309, 'Riverside', NULL);
