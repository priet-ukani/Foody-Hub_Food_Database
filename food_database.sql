-- MariaDB dump 10.19-11.1.2-MariaDB, for Linux (x86_64)
--
-- Host: localhost    Database: food
-- ------------------------------------------------------
-- Server version	11.1.2-MariaDB

/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;
/*!40103 SET @OLD_TIME_ZONE=@@TIME_ZONE */;
/*!40103 SET TIME_ZONE='+00:00' */;
/*!40014 SET @OLD_UNIQUE_CHECKS=@@UNIQUE_CHECKS, UNIQUE_CHECKS=0 */;
/*!40014 SET @OLD_FOREIGN_KEY_CHECKS=@@FOREIGN_KEY_CHECKS, FOREIGN_KEY_CHECKS=0 */;
/*!40101 SET @OLD_SQL_MODE=@@SQL_MODE, SQL_MODE='NO_AUTO_VALUE_ON_ZERO' */;
/*!40111 SET @OLD_SQL_NOTES=@@SQL_NOTES, SQL_NOTES=0 */;

--
-- Table structure for table `Accompany`
--

DROP TABLE IF EXISTS `Accompany`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8 */;
CREATE TABLE `Accompany` (
  `Main_food_item_name` varchar(100) NOT NULL,
  `Accompnied_by_name` varchar(100) NOT NULL,
  PRIMARY KEY (`Main_food_item_name`,`Accompnied_by_name`),
  KEY `Accompnied_by_name` (`Accompnied_by_name`),
  CONSTRAINT `Accompany_ibfk_1` FOREIGN KEY (`Main_food_item_name`) REFERENCES `Food_item` (`Name`) ON DELETE CASCADE ON UPDATE CASCADE,
  CONSTRAINT `Accompany_ibfk_2` FOREIGN KEY (`Accompnied_by_name`) REFERENCES `Food_item` (`Name`) ON DELETE CASCADE ON UPDATE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_520_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `Accompany`
--

LOCK TABLES `Accompany` WRITE;
/*!40000 ALTER TABLE `Accompany` DISABLE KEYS */;
INSERT INTO `Accompany` VALUES
('BUTTER CHICKEN','JEERA RICE'),
('PANEER TIKKA MASALA','JEERA RICE'),
('POTATO FRY','JEERA RICE'),
('BUTTER CHICKEN','ROTI'),
('PANEER TIKKA MASALA','ROTI');
/*!40000 ALTER TABLE `Accompany` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `Brand`
--

DROP TABLE IF EXISTS `Brand`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8 */;
CREATE TABLE `Brand` (
  `Name` varchar(100) NOT NULL,
  `CEO_fname` varchar(100) DEFAULT NULL,
  `CEO_lname` varchar(100) DEFAULT NULL,
  `Year_of_origin` int(11) DEFAULT NULL,
  `Country_of_origin` varchar(100) DEFAULT NULL,
  PRIMARY KEY (`Name`),
  KEY `Country_of_origin` (`Country_of_origin`),
  CONSTRAINT `Brand_ibfk_1` FOREIGN KEY (`Country_of_origin`) REFERENCES `Country` (`Name`) ON DELETE CASCADE ON UPDATE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_520_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `Brand`
--

LOCK TABLES `Brand` WRITE;
/*!40000 ALTER TABLE `Brand` DISABLE KEYS */;
INSERT INTO `Brand` VALUES
('AMUL','JAYEN','MEHTA',1946,'INDIA'),
('BRITANNIA','RAJNEET','KOHLI',1892,'INDIA'),
('NESTLE','MARK','SCHNEIDER',1866,'SWITZERLAND'),
('PARLE','PRAKASH','CHAUHAN',1929,'INDIA'),
('VADILAL','RAMCHANDRABHAI','GANDHI',1907,'INDIA');
/*!40000 ALTER TABLE `Brand` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `Brand_food_item_manufactures`
--

DROP TABLE IF EXISTS `Brand_food_item_manufactures`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8 */;
CREATE TABLE `Brand_food_item_manufactures` (
  `Brand_name` varchar(100) NOT NULL,
  `Food_item_manufactured_name` varchar(100) NOT NULL,
  PRIMARY KEY (`Brand_name`,`Food_item_manufactured_name`),
  KEY `Food_item_manufactured_name` (`Food_item_manufactured_name`),
  CONSTRAINT `Brand_food_item_manufactures_ibfk_1` FOREIGN KEY (`Brand_name`) REFERENCES `Brand` (`Name`) ON DELETE CASCADE ON UPDATE CASCADE,
  CONSTRAINT `Brand_food_item_manufactures_ibfk_2` FOREIGN KEY (`Food_item_manufactured_name`) REFERENCES `Food_item` (`Name`) ON DELETE CASCADE ON UPDATE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_520_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `Brand_food_item_manufactures`
--

LOCK TABLES `Brand_food_item_manufactures` WRITE;
/*!40000 ALTER TABLE `Brand_food_item_manufactures` DISABLE KEYS */;
INSERT INTO `Brand_food_item_manufactures` VALUES
('NESTLE','ATTA MAGGI'),
('AMUL','BANANA ICE CREAM'),
('VADILAL','BANANA ICE CREAM'),
('AMUL','DARK CHOCOLATE'),
('BRITANNIA','GOOD DAY BISCUITS'),
('PARLE','PARLE G BISCUITS');
/*!40000 ALTER TABLE `Brand_food_item_manufactures` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `Colonising`
--

DROP TABLE IF EXISTS `Colonising`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8 */;
CREATE TABLE `Colonising` (
  `Colony` varchar(100) NOT NULL,
  `Coloniser` varchar(100) NOT NULL,
  PRIMARY KEY (`Colony`,`Coloniser`),
  KEY `Coloniser` (`Coloniser`),
  CONSTRAINT `Colonising_ibfk_1` FOREIGN KEY (`Colony`) REFERENCES `Country` (`Name`) ON DELETE CASCADE ON UPDATE CASCADE,
  CONSTRAINT `Colonising_ibfk_2` FOREIGN KEY (`Coloniser`) REFERENCES `Country` (`Name`) ON DELETE CASCADE ON UPDATE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_520_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `Colonising`
--

LOCK TABLES `Colonising` WRITE;
/*!40000 ALTER TABLE `Colonising` DISABLE KEYS */;
INSERT INTO `Colonising` VALUES
('CHINA','ENGLAND'),
('INDIA','ENGLAND'),
('INDIA','PORTUGAL'),
('MEXICO','PORTUGAL'),
('MEXICO','SPAIN');
/*!40000 ALTER TABLE `Colonising` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `Country`
--

DROP TABLE IF EXISTS `Country`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8 */;
CREATE TABLE `Country` (
  `Name` varchar(100) NOT NULL,
  `Ingredient_produced` varchar(100) NOT NULL,
  PRIMARY KEY (`Name`,`Ingredient_produced`),
  KEY `Ingredient_produced` (`Ingredient_produced`),
  CONSTRAINT `Country_ibfk_1` FOREIGN KEY (`Ingredient_produced`) REFERENCES `Ingredient` (`Name`) ON DELETE CASCADE ON UPDATE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_520_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `Country`
--

LOCK TABLES `Country` WRITE;
/*!40000 ALTER TABLE `Country` DISABLE KEYS */;
INSERT INTO `Country` VALUES
('INDIA','BANANA'),
('INDIA','GREEN CHILLI'),
('ENGLAND','MILK'),
('INDIA','MILK'),
('SWITZERLAND','MILK'),
('CHINA','POTATO'),
('INDIA','RED CHILLI'),
('MEXICO','RED CHILLI'),
('CHINA','RICE'),
('PORTUGAL','RICE'),
('INDIA','SALT'),
('CHINA','TOMATO'),
('SPAIN','TOMATO'),
('CHINA','WHEAT'),
('INDIA','WHEAT');
/*!40000 ALTER TABLE `Country` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `Country_climate`
--

DROP TABLE IF EXISTS `Country_climate`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8 */;
CREATE TABLE `Country_climate` (
  `Country` varchar(100) NOT NULL,
  `Climate` varchar(100) NOT NULL,
  PRIMARY KEY (`Country`,`Climate`),
  CONSTRAINT `Country_climate_ibfk_1` FOREIGN KEY (`Country`) REFERENCES `Country` (`Name`) ON DELETE CASCADE ON UPDATE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_520_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `Country_climate`
--

LOCK TABLES `Country_climate` WRITE;
/*!40000 ALTER TABLE `Country_climate` DISABLE KEYS */;
INSERT INTO `Country_climate` VALUES
('CHINA','TEMPERATE DRY'),
('CHINA','TEMPERATE HUMID'),
('ENGLAND','TEMPERATE HUMID'),
('INDIA','TROPICAL DRY'),
('INDIA','TROPICAL HUMID'),
('MEXICO','TROPICAL DRY'),
('PORTUGAL','TEMPERATE HUMID'),
('SPAIN','TEMPERATE HUMID'),
('SWITZERLAND','TEMPERATE DRY');
/*!40000 ALTER TABLE `Country_climate` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `Country_soil_type`
--

DROP TABLE IF EXISTS `Country_soil_type`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8 */;
CREATE TABLE `Country_soil_type` (
  `Country` varchar(100) NOT NULL,
  `Soil_type` varchar(100) NOT NULL,
  PRIMARY KEY (`Country`,`Soil_type`),
  CONSTRAINT `Country_soil_type_ibfk_1` FOREIGN KEY (`Country`) REFERENCES `Country` (`Name`) ON DELETE CASCADE ON UPDATE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_520_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `Country_soil_type`
--

LOCK TABLES `Country_soil_type` WRITE;
/*!40000 ALTER TABLE `Country_soil_type` DISABLE KEYS */;
INSERT INTO `Country_soil_type` VALUES
('CHINA','BLACK'),
('CHINA','RED'),
('INDIA','ALLUVIAL'),
('INDIA','BLACK'),
('INDIA','LATERITE'),
('INDIA','RED');
/*!40000 ALTER TABLE `Country_soil_type` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `Cuisine`
--

DROP TABLE IF EXISTS `Cuisine`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8 */;
CREATE TABLE `Cuisine` (
  `Name` varchar(100) NOT NULL,
  `Country_it_belongs_to` varchar(100) DEFAULT NULL,
  PRIMARY KEY (`Name`),
  KEY `Country_it_belongs_to` (`Country_it_belongs_to`),
  CONSTRAINT `Cuisine_ibfk_1` FOREIGN KEY (`Country_it_belongs_to`) REFERENCES `Country` (`Name`) ON DELETE CASCADE ON UPDATE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_520_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `Cuisine`
--

LOCK TABLES `Cuisine` WRITE;
/*!40000 ALTER TABLE `Cuisine` DISABLE KEYS */;
INSERT INTO `Cuisine` VALUES
('CHINESE','CHINA'),
('BRITISH','ENGLAND'),
('NORTH INDIAN','INDIA'),
('SOUTH INDIAN','INDIA'),
('MEXICAN','MEXICO');
/*!40000 ALTER TABLE `Cuisine` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `DOB_to_age`
--

DROP TABLE IF EXISTS `DOB_to_age`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8 */;
CREATE TABLE `DOB_to_age` (
  `DOB` date NOT NULL,
  `age` int(11) DEFAULT NULL,
  PRIMARY KEY (`DOB`),
  CONSTRAINT `DOB_FK` FOREIGN KEY (`DOB`) REFERENCES `Famous_chef` (`DOB`) ON DELETE CASCADE ON UPDATE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_520_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `DOB_to_age`
--

LOCK TABLES `DOB_to_age` WRITE;
/*!40000 ALTER TABLE `DOB_to_age` DISABLE KEYS */;
INSERT INTO `DOB_to_age` VALUES
('1956-08-08',67),
('1964-04-10',59),
('1966-11-08',57),
('1971-11-14',52),
('1978-02-08',45);
/*!40000 ALTER TABLE `DOB_to_age` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `Famous_chef`
--

DROP TABLE IF EXISTS `Famous_chef`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8 */;
CREATE TABLE `Famous_chef` (
  `First_name` varchar(100) NOT NULL,
  `Last_name` varchar(100) NOT NULL,
  `DOB` date NOT NULL,
  `born_in_country` varchar(100) DEFAULT NULL,
  PRIMARY KEY (`First_name`,`Last_name`),
  UNIQUE KEY `DOB` (`DOB`),
  KEY `born_in_country` (`born_in_country`),
  CONSTRAINT `Famous_chef_ibfk_1` FOREIGN KEY (`born_in_country`) REFERENCES `Country` (`Name`) ON DELETE CASCADE ON UPDATE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_520_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `Famous_chef`
--

LOCK TABLES `Famous_chef` WRITE;
/*!40000 ALTER TABLE `Famous_chef` DISABLE KEYS */;
INSERT INTO `Famous_chef` VALUES
('AUGUSTE','GUSTEAU','1956-08-08','SPAIN'),
('GORDON','RAMSAY','1966-11-08','ENGLAND'),
('RANVEER','BRAR','1978-02-08','INDIA'),
('SANJEEV','KAPOOR','1964-04-10','INDIA'),
('VIKAS','KHANNA','1971-11-14','INDIA');
/*!40000 ALTER TABLE `Famous_chef` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `Famous_restaurants`
--

DROP TABLE IF EXISTS `Famous_restaurants`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8 */;
CREATE TABLE `Famous_restaurants` (
  `Owner_first_name` varchar(100) DEFAULT NULL,
  `Owner_last_name` varchar(100) DEFAULT NULL,
  `Head_chef_first_name` varchar(100) DEFAULT NULL,
  `Head_chef_last_name` varchar(100) DEFAULT NULL,
  `Branch_Name` varchar(100) NOT NULL,
  `Branch_Location_street` varchar(100) NOT NULL,
  `Branch_Location_city` varchar(100) NOT NULL,
  `Branch_Location_state` varchar(100) NOT NULL,
  `Branch_Location_country` varchar(100) NOT NULL,
  `Michelin_stars` int(11) DEFAULT NULL,
  `Year_of_establishment` year(4) DEFAULT NULL,
  PRIMARY KEY (`Branch_Name`,`Branch_Location_street`,`Branch_Location_city`,`Branch_Location_state`,`Branch_Location_country`),
  KEY `Branch_Location_country` (`Branch_Location_country`),
  CONSTRAINT `Famous_restaurants_ibfk_1` FOREIGN KEY (`Branch_Location_country`) REFERENCES `Country` (`Name`) ON DELETE CASCADE ON UPDATE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_520_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `Famous_restaurants`
--

LOCK TABLES `Famous_restaurants` WRITE;
/*!40000 ALTER TABLE `Famous_restaurants` DISABLE KEYS */;
INSERT INTO `Famous_restaurants` VALUES
('MUKESH','PANDEY','SAMEER','TANEJA','BENARES','12a Berkeley Square','MAYFAIR','LONDON','ENGLAND',1,2003),
(NULL,NULL,NULL,NULL,'HALDIRAMS','CONNAUGHT PLACE','NEW DELHI','DELHI','INDIA',0,1937),
(NULL,NULL,NULL,NULL,'HALDIRAMS','Sarath City Capital Mall, Gachibowli','HYDERABAD','TELANGANA','INDIA',69,1937),
(NULL,NULL,NULL,NULL,'NIMRAH CAFE','CHARMINAR','HYDERABAD','TELANGANA','INDIA',0,1993),
(NULL,NULL,NULL,NULL,'PISTA HOUSE','Etebar Chowk, Kotla Alijah','HYDERABAD','TELANGANA','INDIA',0,1997);
/*!40000 ALTER TABLE `Famous_restaurants` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `Food_item`
--

DROP TABLE IF EXISTS `Food_item`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8 */;
CREATE TABLE `Food_item` (
  `Name` varchar(100) NOT NULL,
  `IsItVeg` tinyint(1) DEFAULT NULL,
  PRIMARY KEY (`Name`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_520_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `Food_item`
--

LOCK TABLES `Food_item` WRITE;
/*!40000 ALTER TABLE `Food_item` DISABLE KEYS */;
INSERT INTO `Food_item` VALUES
('ATTA MAGGI',1),
('BANANA ICE CREAM',1),
('BUTTER CHICKEN',0),
('DARK CHOCOLATE',1),
('GOOD DAY BISCUITS',1),
('JEERA RICE',1),
('OMELETTE',0),
('PANEER TIKKA MASALA',1),
('PANEER TIKKI',1),
('PARLE G BISCUITS',1),
('POTATO FRY',1),
('ROTI',1);
/*!40000 ALTER TABLE `Food_item` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `Food_item_constitutes_of`
--

DROP TABLE IF EXISTS `Food_item_constitutes_of`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8 */;
CREATE TABLE `Food_item_constitutes_of` (
  `Food_item_name` varchar(100) NOT NULL,
  `Ingredient_name` varchar(100) NOT NULL,
  PRIMARY KEY (`Food_item_name`,`Ingredient_name`),
  KEY `Ingredient_name` (`Ingredient_name`),
  CONSTRAINT `Food_item_constitutes_of_ibfk_1` FOREIGN KEY (`Food_item_name`) REFERENCES `Food_item` (`Name`) ON DELETE CASCADE ON UPDATE CASCADE,
  CONSTRAINT `Food_item_constitutes_of_ibfk_2` FOREIGN KEY (`Ingredient_name`) REFERENCES `Ingredient` (`Name`) ON DELETE CASCADE ON UPDATE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_520_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `Food_item_constitutes_of`
--

LOCK TABLES `Food_item_constitutes_of` WRITE;
/*!40000 ALTER TABLE `Food_item_constitutes_of` DISABLE KEYS */;
INSERT INTO `Food_item_constitutes_of` VALUES
('BANANA ICE CREAM','BANANA'),
('PANEER TIKKA MASALA','BLACK PEPPER'),
('PANEER TIKKI','BLACK PEPPER'),
('BUTTER CHICKEN','CHICKEN'),
('ATTA MAGGI','CUMIN SEEDS'),
('JEERA RICE','CUMIN SEEDS'),
('PANEER TIKKA MASALA','CUMIN SEEDS'),
('POTATO FRY','CUMIN SEEDS'),
('OMELETTE','EGG'),
('BUTTER CHICKEN','GARLIC'),
('PANEER TIKKA MASALA','GARLIC'),
('BUTTER CHICKEN','GINGER'),
('PANEER TIKKA MASALA','GINGER'),
('ATTA MAGGI','GREEN CHILLI'),
('OMELETTE','GREEN CHILLI'),
('PANEER TIKKA MASALA','GREEN CHILLI'),
('BANANA ICE CREAM','MILK'),
('PANEER TIKKA MASALA','PANEER'),
('PANEER TIKKI','PANEER'),
('POTATO FRY','POTATO'),
('BUTTER CHICKEN','RED CHILLI'),
('POTATO FRY','RED CHILLI'),
('JEERA RICE','RICE'),
('ATTA MAGGI','SALT'),
('BUTTER CHICKEN','SALT'),
('PANEER TIKKA MASALA','SALT'),
('PANEER TIKKI','SALT'),
('POTATO FRY','SALT'),
('BANANA ICE CREAM','SUGAR'),
('BUTTER CHICKEN','TOMATO'),
('PANEER TIKKA MASALA','TOMATO'),
('PANEER TIKKA MASALA','TURMERIC'),
('POTATO FRY','TURMERIC'),
('ATTA MAGGI','WHEAT FLOUR'),
('ROTI','WHEAT FLOUR');
/*!40000 ALTER TABLE `Food_item_constitutes_of` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `Food_item_type`
--

DROP TABLE IF EXISTS `Food_item_type`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8 */;
CREATE TABLE `Food_item_type` (
  `Food_item_name` varchar(100) NOT NULL,
  `Type` varchar(100) NOT NULL,
  PRIMARY KEY (`Food_item_name`,`Type`),
  CONSTRAINT `Food_item_type_ibfk_1` FOREIGN KEY (`Food_item_name`) REFERENCES `Food_item` (`Name`) ON DELETE CASCADE ON UPDATE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_520_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `Food_item_type`
--

LOCK TABLES `Food_item_type` WRITE;
/*!40000 ALTER TABLE `Food_item_type` DISABLE KEYS */;
INSERT INTO `Food_item_type` VALUES
('BANANA ICE CREAM','DESSERT'),
('BUTTER CHICKEN','MAIN COURSE'),
('JEERA RICE','MAIN COURSE'),
('OMELETTE','BREAKFAST'),
('PANEER TIKKA MASALA','MAIN COURSE'),
('PANEER TIKKI','APPETIZER'),
('POTATO FRY','APPETIZER'),
('POTATO FRY','MAIN COURSE');
/*!40000 ALTER TABLE `Food_item_type` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `Ingredient`
--

DROP TABLE IF EXISTS `Ingredient`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8 */;
CREATE TABLE `Ingredient` (
  `Name` varchar(100) NOT NULL,
  `Type` varchar(100) DEFAULT NULL,
  PRIMARY KEY (`Name`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_520_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `Ingredient`
--

LOCK TABLES `Ingredient` WRITE;
/*!40000 ALTER TABLE `Ingredient` DISABLE KEYS */;
INSERT INTO `Ingredient` VALUES
('BANANA','FRUITS'),
('BLACK PEPPER','SPICES'),
('CHEESE','DAIRY'),
('CHICKEN','POULTRY'),
('CUMIN SEEDS','SPICES'),
('CURD','DAIRY'),
('EGG','POULTRY'),
('GARLIC','VEGETABLES'),
('GINGER','ROOTS'),
('GREEN CHILLI','VEGETABLES'),
('MILK','DAIRY'),
('MUSTARD SEEDS','SPICES'),
('PANEER','DAIRY'),
('POTATO','VEGETABLES'),
('RED CHILLI','VEGETABLES'),
('RICE','GRAINS'),
('SALT','CONDIMENTS'),
('SUGAR','CONDIMENTS'),
('TOMATO','VEGETABLES'),
('TURMERIC','SPICES'),
('WHEAT','GRAINS'),
('WHEAT FLOUR','OTHER');
/*!40000 ALTER TABLE `Ingredient` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `Ingredient_cropping_season`
--

DROP TABLE IF EXISTS `Ingredient_cropping_season`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8 */;
CREATE TABLE `Ingredient_cropping_season` (
  `Ingredient_name` varchar(100) NOT NULL,
  `Cropping_season` varchar(100) NOT NULL,
  PRIMARY KEY (`Ingredient_name`,`Cropping_season`),
  CONSTRAINT `Ingredient_cropping_season_ibfk_1` FOREIGN KEY (`Ingredient_name`) REFERENCES `Ingredient` (`Name`) ON DELETE CASCADE ON UPDATE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_520_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `Ingredient_cropping_season`
--

LOCK TABLES `Ingredient_cropping_season` WRITE;
/*!40000 ALTER TABLE `Ingredient_cropping_season` DISABLE KEYS */;
INSERT INTO `Ingredient_cropping_season` VALUES
('BANANA','ALL-YEAR'),
('GREEN CHILLI','KHARIF'),
('MUSTARD SEEDS','RABI'),
('POTATO','ZAID'),
('RED CHILLI','KHARIF'),
('RICE','KHARIF'),
('TOMATO','ZAID'),
('WHEAT','RABI');
/*!40000 ALTER TABLE `Ingredient_cropping_season` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `Ingredient_nutrients`
--

DROP TABLE IF EXISTS `Ingredient_nutrients`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8 */;
CREATE TABLE `Ingredient_nutrients` (
  `Ingredient_name` varchar(100) NOT NULL,
  `Nutrient` varchar(100) NOT NULL,
  PRIMARY KEY (`Ingredient_name`,`Nutrient`),
  CONSTRAINT `Ingredient_nutrients_ibfk_1` FOREIGN KEY (`Ingredient_name`) REFERENCES `Ingredient` (`Name`) ON DELETE CASCADE ON UPDATE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_520_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `Ingredient_nutrients`
--

LOCK TABLES `Ingredient_nutrients` WRITE;
/*!40000 ALTER TABLE `Ingredient_nutrients` DISABLE KEYS */;
INSERT INTO `Ingredient_nutrients` VALUES
('BANANA','POTASSIUM'),
('CHICKEN','PROTEIN'),
('EGG','PROTEIN'),
('GREEN CHILLI','VITAMIN C'),
('GREEN CHILLI','VITAMIN E'),
('MILK','CALCIUM'),
('MILK','PROTEIN'),
('RED CHILLI','VITAMIN C'),
('TOMATO','VITAMIN C'),
('WHEAT','CARBOHYDRATES'),
('WHEAT','FIBERS');
/*!40000 ALTER TABLE `Ingredient_nutrients` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `Ingredient_soil_required`
--

DROP TABLE IF EXISTS `Ingredient_soil_required`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8 */;
CREATE TABLE `Ingredient_soil_required` (
  `Ingredient_name` varchar(100) NOT NULL,
  `Soil_required` varchar(100) NOT NULL,
  PRIMARY KEY (`Ingredient_name`,`Soil_required`),
  CONSTRAINT `Ingredient_soil_required_ibfk_1` FOREIGN KEY (`Ingredient_name`) REFERENCES `Ingredient` (`Name`) ON DELETE CASCADE ON UPDATE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_520_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `Ingredient_soil_required`
--

LOCK TABLES `Ingredient_soil_required` WRITE;
/*!40000 ALTER TABLE `Ingredient_soil_required` DISABLE KEYS */;
INSERT INTO `Ingredient_soil_required` VALUES
('BANANA','ALL'),
('GREEN CHILLI','BLACK'),
('POTATO','ALL'),
('RED CHILLI','BLACK'),
('RICE','RED'),
('TOMATO','LATERITE'),
('WHEAT','ALLUVIAL');
/*!40000 ALTER TABLE `Ingredient_soil_required` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `Organisation`
--

DROP TABLE IF EXISTS `Organisation`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8 */;
CREATE TABLE `Organisation` (
  `Name` varchar(100) NOT NULL,
  `CEO_fname` varchar(100) DEFAULT NULL,
  `CEO_lname` varchar(100) DEFAULT NULL,
  `Year_of_origin` year(4) DEFAULT NULL,
  `Oversees_country` varchar(100) DEFAULT NULL,
  PRIMARY KEY (`Name`),
  KEY `Oversees_country` (`Oversees_country`),
  CONSTRAINT `Organisation_ibfk_1` FOREIGN KEY (`Oversees_country`) REFERENCES `Country` (`Name`) ON DELETE CASCADE ON UPDATE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_520_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `Organisation`
--

LOCK TABLES `Organisation` WRITE;
/*!40000 ALTER TABLE `Organisation` DISABLE KEYS */;
INSERT INTO `Organisation` VALUES
('AECOSAN','RAFAEL','ALDAY',2001,'SPAIN'),
('FSA','EMILY','MILES',1935,'ENGLAND'),
('FSSAI','GANJI KAMALA','RAO',2008,'INDIA'),
('FSVO','HANS','WYSS',2014,'SWITZERLAND'),
('NMPA','BI','JINGQUAN',1950,'CHINA');
/*!40000 ALTER TABLE `Organisation` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `Preparation`
--

DROP TABLE IF EXISTS `Preparation`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8 */;
CREATE TABLE `Preparation` (
  `Food_item_name` varchar(100) NOT NULL,
  `Cuisine_name` varchar(100) NOT NULL,
  `Technique_used_name` varchar(100) NOT NULL,
  `Ingredient_name` varchar(100) NOT NULL,
  `Time_taken_minutes` int(11) DEFAULT NULL,
  PRIMARY KEY (`Food_item_name`,`Cuisine_name`,`Technique_used_name`,`Ingredient_name`),
  KEY `Cuisine_name` (`Cuisine_name`),
  KEY `Technique_used_name` (`Technique_used_name`),
  KEY `Ingredient_name` (`Ingredient_name`),
  CONSTRAINT `Preparation_ibfk_1` FOREIGN KEY (`Food_item_name`) REFERENCES `Food_item` (`Name`) ON DELETE CASCADE ON UPDATE CASCADE,
  CONSTRAINT `Preparation_ibfk_2` FOREIGN KEY (`Cuisine_name`) REFERENCES `Cuisine` (`Name`) ON DELETE CASCADE ON UPDATE CASCADE,
  CONSTRAINT `Preparation_ibfk_3` FOREIGN KEY (`Technique_used_name`) REFERENCES `Technique` (`Name`) ON DELETE CASCADE ON UPDATE CASCADE,
  CONSTRAINT `Preparation_ibfk_4` FOREIGN KEY (`Ingredient_name`) REFERENCES `Ingredient` (`Name`) ON DELETE CASCADE ON UPDATE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_520_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `Preparation`
--

LOCK TABLES `Preparation` WRITE;
/*!40000 ALTER TABLE `Preparation` DISABLE KEYS */;
INSERT INTO `Preparation` VALUES
('BUTTER CHICKEN','NORTH INDIAN','MARINATING','CHICKEN',100),
('JEERA RICE','NORTH INDIAN','BOILING','RICE',20),
('OMELETTE','BRITISH','FRYING','EGG',4),
('PANEER TIKKI','NORTH INDIAN','GRILLING','PANEER',5),
('POTATO FRY','NORTH INDIAN','FRYING','POTATO',7),
('POTATO FRY', 'NORTH INDIAN', 'CUTTING', 'POTATO', 3);
/*!40000 ALTER TABLE `Preparation` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `Processed_using`
--

DROP TABLE IF EXISTS `Processed_using`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8 */;
CREATE TABLE `Processed_using` (
  `Source_name` varchar(100) NOT NULL,
  `Product_name` varchar(100) NOT NULL,
  `Technique_name` varchar(100) NOT NULL,
  PRIMARY KEY (`Source_name`,`Product_name`,`Technique_name`),
  KEY `Product_name` (`Product_name`),
  KEY `Technique_name` (`Technique_name`),
  CONSTRAINT `Processed_using_ibfk_1` FOREIGN KEY (`Source_name`) REFERENCES `Ingredient` (`Name`) ON DELETE CASCADE ON UPDATE CASCADE,
  CONSTRAINT `Processed_using_ibfk_2` FOREIGN KEY (`Product_name`) REFERENCES `Ingredient` (`Name`) ON DELETE CASCADE ON UPDATE CASCADE,
  CONSTRAINT `Processed_using_ibfk_3` FOREIGN KEY (`Technique_name`) REFERENCES `Technique` (`Name`) ON DELETE CASCADE ON UPDATE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_520_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `Processed_using`
--

LOCK TABLES `Processed_using` WRITE;
/*!40000 ALTER TABLE `Processed_using` DISABLE KEYS */;
INSERT INTO `Processed_using` VALUES
('MILK','CHEESE','CHEESEMAKING'),
('EGG','CHICKEN','INCUBATION'),
('MILK','CURD','CURDLING'),
('CHICKEN','EGG','LAYING'),
('CURD','PANEER','CURDLING'),
('WHEAT','WHEAT FLOUR','MILLING');
/*!40000 ALTER TABLE `Processed_using` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `Restaurant_cuisine_served`
--

DROP TABLE IF EXISTS `Restaurant_cuisine_served`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8 */;
CREATE TABLE `Restaurant_cuisine_served` (
  `Cuisine_served` varchar(100) NOT NULL,
  `Branch_Name` varchar(100) NOT NULL,
  `Branch_Location_street` varchar(100) NOT NULL,
  `Branch_Location_city` varchar(100) NOT NULL,
  `Branch_Location_state` varchar(100) NOT NULL,
  `Branch_Location_country` varchar(100) NOT NULL,
  PRIMARY KEY (`Branch_Name`,`Branch_Location_street`,`Branch_Location_city`,`Branch_Location_state`,`Branch_Location_country`,`Cuisine_served`),
  KEY `Cuisine_FK` (`Cuisine_served`),
  CONSTRAINT `Cuisine_FK` FOREIGN KEY (`Cuisine_served`) REFERENCES `Cuisine` (`Name`) ON DELETE CASCADE ON UPDATE CASCADE,
  CONSTRAINT `Restaurant_FK` FOREIGN KEY (`Branch_Name`, `Branch_Location_street`, `Branch_Location_city`, `Branch_Location_state`, `Branch_Location_country`) REFERENCES `Famous_restaurants` (`Branch_Name`, `Branch_Location_street`, `Branch_Location_city`, `Branch_Location_state`, `Branch_Location_country`) ON DELETE CASCADE ON UPDATE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_520_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `Restaurant_cuisine_served`
--

LOCK TABLES `Restaurant_cuisine_served` WRITE;
/*!40000 ALTER TABLE `Restaurant_cuisine_served` DISABLE KEYS */;
INSERT INTO `Restaurant_cuisine_served` VALUES
('CHINESE','PISTA HOUSE','Etebar Chowk, Kotla Alijah','HYDERABAD','TELANGANA','INDIA'),
('NORTH INDIAN','BENARES','12a Berkeley Square','MAYFAIR','LONDON','ENGLAND'),
('NORTH INDIAN','HALDIRAMS','CONNAUGHT PLACE','NEW DELHI','DELHI','INDIA'),
('NORTH INDIAN','HALDIRAMS','Sarath City Capital Mall, Gachibowli','HYDERABAD','TELANGANA','INDIA'),
('NORTH INDIAN','NIMRAH CAFE','CHARMINAR','HYDERABAD','TELANGANA','INDIA'),
('SOUTH INDIAN','HALDIRAMS','CONNAUGHT PLACE','NEW DELHI','DELHI','INDIA'),
('SOUTH INDIAN','HALDIRAMS','Sarath City Capital Mall, Gachibowli','HYDERABAD','TELANGANA','INDIA'),
('SOUTH INDIAN','NIMRAH CAFE','CHARMINAR','HYDERABAD','TELANGANA','INDIA'),
('SOUTH INDIAN','PISTA HOUSE','Etebar Chowk, Kotla Alijah','HYDERABAD','TELANGANA','INDIA');
/*!40000 ALTER TABLE `Restaurant_cuisine_served` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `Specialised_chef`
--

DROP TABLE IF EXISTS `Specialised_chef`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8 */;
CREATE TABLE `Specialised_chef` (
  `Chef_first_name` varchar(100) NOT NULL,
  `Chef_last_name` varchar(100) NOT NULL,
  `Specialised_in_cuisine` varchar(100) NOT NULL,
  PRIMARY KEY (`Chef_first_name`,`Chef_last_name`,`Specialised_in_cuisine`),
  KEY `Specialised_in_cuisine` (`Specialised_in_cuisine`),
  CONSTRAINT `Specialised_chef_ibfk_1` FOREIGN KEY (`Chef_first_name`, `Chef_last_name`) REFERENCES `Famous_chef` (`First_name`, `Last_name`) ON DELETE CASCADE ON UPDATE CASCADE,
  CONSTRAINT `Specialised_chef_ibfk_2` FOREIGN KEY (`Specialised_in_cuisine`) REFERENCES `Cuisine` (`Name`) ON DELETE CASCADE ON UPDATE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_520_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `Specialised_chef`
--

LOCK TABLES `Specialised_chef` WRITE;
/*!40000 ALTER TABLE `Specialised_chef` DISABLE KEYS */;
INSERT INTO `Specialised_chef` VALUES
('GORDON','RAMSAY','BRITISH'),
('AUGUSTE','GUSTEAU','CHINESE'),
('RANVEER','BRAR','NORTH INDIAN'),
('SANJEEV','KAPOOR','NORTH INDIAN'),
('SANJEEV','KAPOOR','SOUTH INDIAN'),
('VIKAS','KHANNA','NORTH INDIAN');
/*!40000 ALTER TABLE `Specialised_chef` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `Technique`
--

DROP TABLE IF EXISTS `Technique`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8 */;
CREATE TABLE `Technique` (
  `Name` varchar(100) NOT NULL,
  `Equipment_used` varchar(100) DEFAULT NULL,
  PRIMARY KEY (`Name`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_520_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `Technique`
--

LOCK TABLES `Technique` WRITE;
/*!40000 ALTER TABLE `Technique` DISABLE KEYS */;
INSERT INTO `Technique` VALUES
('BOILING','POT'),
('CHEESEMAKING','CHEESEMAKER'),
('CURDLING','BOWL/VESSEL'),
('CUTTING','KNIFE'),
('FRYING','PAN'),
('GRILLING','GRILL'),
('GRINDING','GRINDER'),
('INCUBATION','INCUBATOR'),
('MARINATING','BOWL/VESSEL'),
('MILLING','MILL'),
('SAUTEEING','PAN'),
('STEAMING','COOKER');
/*!40000 ALTER TABLE `Technique` ENABLE KEYS */;
UNLOCK TABLES;
/*!40103 SET TIME_ZONE=@OLD_TIME_ZONE */;

/*!40101 SET SQL_MODE=@OLD_SQL_MODE */;
/*!40014 SET FOREIGN_KEY_CHECKS=@OLD_FOREIGN_KEY_CHECKS */;
/*!40014 SET UNIQUE_CHECKS=@OLD_UNIQUE_CHECKS */;
/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
/*!40111 SET SQL_NOTES=@OLD_SQL_NOTES */;

-- Dump completed on 2023-12-03  3:01:26
