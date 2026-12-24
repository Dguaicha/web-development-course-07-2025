-- --------------------------------------------------------
-- Host:                         127.0.0.1
-- Versión del servidor:         10.4.32-MariaDB - mariadb.org binary distribution
-- SO del servidor:              Win64
-- HeidiSQL Versión:             12.10.0.7000
-- --------------------------------------------------------

/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET NAMES utf8 */;
/*!50503 SET NAMES utf8mb4 */;
/*!40103 SET @OLD_TIME_ZONE=@@TIME_ZONE */;
/*!40103 SET TIME_ZONE='+00:00' */;
/*!40014 SET @OLD_FOREIGN_KEY_CHECKS=@@FOREIGN_KEY_CHECKS, FOREIGN_KEY_CHECKS=0 */;
/*!40101 SET @OLD_SQL_MODE=@@SQL_MODE, SQL_MODE='NO_AUTO_VALUE_ON_ZERO' */;
/*!40111 SET @OLD_SQL_NOTES=@@SQL_NOTES, SQL_NOTES=0 */;


-- Volcando estructura de base de datos para facturacion
CREATE DATABASE IF NOT EXISTS `facturacion` /*!40100 DEFAULT CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci */;
USE `facturacion`;

-- Volcando estructura para tabla facturacion.factura
CREATE TABLE IF NOT EXISTS `factura` (
  `id` bigint(20) NOT NULL AUTO_INCREMENT,
  `producto` varchar(100) NOT NULL DEFAULT '0',
  `cantidad` int(11) NOT NULL DEFAULT 0,
  `precio` decimal(18,2) NOT NULL DEFAULT 0.00,
  `total` decimal(18,2) NOT NULL DEFAULT 0.00,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=24 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- Volcando datos para la tabla facturacion.factura: ~17 rows (aproximadamente)
INSERT INTO `factura` (`id`, `producto`, `cantidad`, `precio`, `total`) VALUES
	(1, 'Mouse', 6, 11.00, 66.00),
	(2, 'Teclado', 1, 2.00, 2.00),
	(3, 'Monitor', 3, 7.00, 21.00),
	(4, 'Camara', 8, 5.50, 44.00),
	(5, 'USB', 5, 8.50, 42.50),
	(6, 'Parlantes', 8, 7.90, 63.20),
	(7, 'Tablet', 7, 7.10, 49.70),
	(8, 'Play', 8, 8.80, 70.40),
	(10, 'PC2', 1, 1.10, 1.10),
	(11, 'PC3', 3, 3.30, 9.90),
	(12, 'PC4', 4, 4.40, 17.60),
	(13, 'PC5', 5, 5.50, 27.50),
	(14, 'PC66', 66, 6.66, 439.56),
	(18, 'Papel', 2, 8.60, 17.20),
	(19, 'Esfero', 7, 9.30, 65.10),
	(20, 'Lapiz', 8, 15.50, 124.00),
	(21, 'Clip', 3, 4.00, 12.00),
	(22, 'Zapato', 8, 78.30, 626.40),
	(23, 'Media', 9, 7.00, 63.00);

/*!40103 SET TIME_ZONE=IFNULL(@OLD_TIME_ZONE, 'system') */;
/*!40101 SET SQL_MODE=IFNULL(@OLD_SQL_MODE, '') */;
/*!40014 SET FOREIGN_KEY_CHECKS=IFNULL(@OLD_FOREIGN_KEY_CHECKS, 1) */;
/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40111 SET SQL_NOTES=IFNULL(@OLD_SQL_NOTES, 1) */;
