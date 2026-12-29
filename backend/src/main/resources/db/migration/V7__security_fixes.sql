-- Invalidation des jetons après un changement de mot de passe
ALTER TABLE users ADD COLUMN token_version INT NOT NULL DEFAULT 0;

-- Un seul compte par adresse, quelle que soit la casse. Si des doublons existent déjà, ils sont signalés
-- (à fusionner à la main) sans bloquer le démarrage ; l'inscription les refuse de toute façon.
DO $$
BEGIN
    IF EXISTS (SELECT 1 FROM users GROUP BY lower(email) HAVING count(*) > 1) THEN
        RAISE WARNING 'Comptes en double (casse différente) : index unique non créé';
    ELSE
        CREATE UNIQUE INDEX uk_users_email_lower ON users (lower(email));
    END IF;
END $$;
