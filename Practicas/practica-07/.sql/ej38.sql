BEGIN TRANSACTION;

    -- Actualizar a Premium al usuario 2 (marta_rock)
    UPDATE dbo.usuarios
    SET plan_suscripcion = 'Premium'
    WHERE usuario_id = 2;

    -- Consultar el valor actual dentro de la transacción
    SELECT 'Dentro de la transacción, tras el UPDATE' AS Momento, plan_suscripcion
    FROM dbo.usuarios
    WHERE usuario_id = 2;

-- Deshacer los cambios para que no se guarden
ROLLBACK TRANSACTION;

-- Consultar de nuevo tras el ROLLBACK para comprobar que volvió a 'Free'
SELECT 'Después del ROLLBACK' AS Momento, plan_suscripcion
FROM dbo.usuarios
WHERE usuario_id = 2;