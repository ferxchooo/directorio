from pymongo import MongoClient

MONGO_URI = "mongodb+srv://user_directorio:YUjM74NdkJkvrWtP@cluster0.5x95bfb.mongodb.net/?retryWrites=true&w=majority&tls=true&tlsAllowInvalidCertificates=true"

try:
    client = MongoClient(MONGO_URI)
    db = client['gestion_turismo']
    coleccion = db['participantes']

    coleccion.delete_many({})

    participantes_masivos = [
        {
            "nombre": "Abraham Aldama Valeriano",
            "municipio": "Temoaya",
            "direccion": "",
            "edad": "",
            "correo": "aaldamavaleriano@gmail.com",
            "telefono": "55 5193 4048",
            "programa": "Pueblos Mágicos"
        },
        {
            "nombre": "Agustin Ramirez Benitez",
            "municipio": "Teotihuacan",
            "direccion": "",
            "edad": "",
            "correo": "agustinneu@yahoo.com",
            "telefono": "55 2448 1168",
            "programa": "Pueblos Mágicos"
        },
        {
            "nombre": "Agustín Carlos Cruz Castro",
            "municipio": "Amanalco",
            "direccion": "Prolongación 16 de Septiembre, Colonia Centro, Amanalco de Becerra",
            "edad": "41",
            "correo": "doof_c@hotmail.com",
            "telefono": "5531040890",
            "programa": "Pueblos con Encanto"
        },
        {
            "nombre": "Alejandro David Lagunas Fuentes",
            "municipio": "Tonatico",
            "direccion": "",
            "edad": "",
            "correo": "alejandrolagunas839@gmail.com",
            "telefono": "726 162 9907",
            "programa": "Pueblos Mágicos"
        },
        {
            "nombre": "Alejandro Ricardo Valdez Pérez",
            "municipio": "Jiquiplico",
            "direccion": "Calle Benito Juárez García sur san José del sitio Jiquipilco",
            "edad": "54",
            "correo": "ale.turismo71@gmail.com",
            "telefono": "7221301070",
            "programa": "Pueblos con Encanto"
        },
        {
            "nombre": "Alejandro Valdez Hernández",
            "municipio": "Jiquiplico",
            "direccion": "Calle Benito Juárez García sur, San Jose del Sitio, Jiquipilco",
            "edad": "24",
            "correo": "alevalenciaga14@gmail.com",
            "telefono": "5534675027",
            "programa": "Pueblos con Encanto"
        },
        {
            "nombre": "Alonso Estrada Nieto",
            "municipio": "Tepotzotlan",
            "direccion": "",
            "edad": "",
            "correo": "alonso_estrada@yahoo.com.mx",
            "telefono": "55 3710 0571",
            "programa": "Pueblos Mágicos"
        },
        {
            "nombre": "Amayali Marlene Noguez Mendoza",
            "municipio": "Jilotepec",
            "direccion": "",
            "edad": "",
            "correo": "amanalynoguez@hotmail.com",
            "telefono": "55 3747 6329",
            "programa": "Pueblos Mágicos"
        },
        {
            "nombre": "Ana Laura Gomez Rayon",
            "municipio": "Tlalmanalco",
            "direccion": "Valle de Cauca 231, Valle de Aragon, Tlalmanalco",
            "edad": "37",
            "correo": "agomezrayon@gmail.com",
            "telefono": "5518804511",
            "programa": "Pueblos con Encanto"
        },
        {
            "nombre": "Andres Yovani García Vergara",
            "municipio": "Sultepec",
            "direccion": "Calle Cruz de Piedra, s/n Capula",
            "edad": "36",
            "correo": "coatl_caft@hotmail.com",
            "telefono": "7225067352",
            "programa": "Pueblos con Encanto"
        },
        {
            "nombre": "Ariana Jiménez Jiménez",
            "municipio": "Amecameca",
            "direccion": "Calle Nicolás bravo#146, esquina con Ignacio Allende, Amecameca",
            "edad": "43",
            "correo": "arian3jim@gmail.com",
            "telefono": "5539909118",
            "programa": "Pueblos con Encanto"
        },
        {
            "nombre": "Axel Uriel González Hernández",
            "municipio": "Zacualpan",
            "direccion": "Cerrada la Chapuza, Barrio San Jose Zacualpan",
            "edad": "25",
            "correo": "axelurielgonzalezhernandez0@gmail.com",
            "telefono": "7211078864",
            "programa": "Pueblos con Encanto"
        },
        {
            "nombre": "Baltazar Almazan Coreño",
            "municipio": "Tepotzotlan",
            "direccion": "",
            "edad": "",
            "correo": "corenobaltazar@gmail.com",
            "telefono": "56 3434 7051",
            "programa": "Pueblos Mágicos"
        },
        {
            "nombre": "Berenice González Gómez",
            "municipio": "El Oro",
            "direccion": "La Presa Brockman",
            "edad": "28",
            "correo": "berenicegonzalezgomez287@gmail.com",
            "telefono": "7123422833",
            "programa": "Pueblos con Encanto"
        },
        {
            "nombre": "Bidkar Hadid Rebollar Diaz",
            "municipio": "Valle de Bravo",
            "direccion": "",
            "edad": "",
            "correo": "bidkardiaz0@gmail.com",
            "telefono": "726 116 3421",
            "programa": "Pueblos Mágicos"
        },
        {
            "nombre": "Blanca Ivonne Sanchez Sanchez",
            "municipio": "San martin de las piramides",
            "direccion": "",
            "edad": "",
            "correo": "ivonnesanchez0107@gmail.com",
            "telefono": "56 5235 9204",
            "programa": "Pueblos Mágicos"
        },
        {
            "nombre": "Brenda Paola Sánchez Osorio",
            "municipio": "Valle de Bravo",
            "direccion": "",
            "edad": "",
            "correo": "bpsosorio@gmail.com",
            "telefono": "722 8218536",
            "programa": "Pueblos Mágicos"
        },
        {
            "nombre": "Camilo Norberto Primo",
            "municipio": "Donato Guerra",
            "direccion": "Cabecera de Indígenas primer cuartel. Donato Guerra Estado de México",
            "edad": "33",
            "correo": "kprimoprimo@gmail.com",
            "telefono": "7224390454",
            "programa": "Pueblos con Encanto"
        },
        {
            "nombre": "Carlos Covarrubias Osornio",
            "municipio": "Aculco",
            "direccion": "",
            "edad": "",
            "correo": "carloscovosornio@gmail.com",
            "telefono": "712 211 1401",
            "programa": "Pueblos Mágicos"
        },
        {
            "nombre": "Carolina Ramirez Najera",
            "municipio": "Metepec",
            "direccion": "",
            "edad": "",
            "correo": "carolina110875@gmail.com",
            "telefono": "722 7010443",
            "programa": "Pueblos Mágicos"
        },
        {
            "nombre": "Cesar Alejandro Abundez Elizalde",
            "municipio": "Otumba",
            "direccion": "",
            "edad": "",
            "correo": "caleabundez@gmail.com",
            "telefono": "56 4363 4360",
            "programa": "Pueblos Mágicos"
        },
        {
            "nombre": "Cesar Gonzalez Pavón",
            "municipio": "Lerma",
            "direccion": "Priv. Insurgentes #2, San Lorenzo Huizizilapan, Lerma.",
            "edad": "27",
            "correo": "gonzalezpavoncesar@gmail.com",
            "telefono": "7222233463",
            "programa": "Pueblos con Encanto"
        },
        {
            "nombre": "Daniel Hernández Córdoba",
            "municipio": "Amecameca",
            "direccion": "4ta Cerrada de Insurgentes #44 Amecameca",
            "edad": "32",
            "correo": "danyhernandez.guidemountain@gmail.com",
            "telefono": "55 8313 3225",
            "programa": "Pueblos con Encanto"
        },
        {
            "nombre": "Daniela Monserrat Garduño Soto",
            "municipio": "El Oro",
            "direccion": "domicilio conocido el crucero, El Oro.",
            "edad": "31",
            "correo": "danielagarduno8@gmail.com",
            "telefono": "7121007945",
            "programa": "Pueblos con Encanto"
        },
        {
            "nombre": "Daniela Saavedra Bautista",
            "municipio": "Tepetlaoxtoc",
            "direccion": "Calle barranquilla s/n los reyes nopala, Tepetlaoxtoc",
            "edad": "29",
            "correo": "lizz.narvaez.meza@gmail.com",
            "telefono": "5545686199",
            "programa": "Pueblos con Encanto"
        },
        {
            "nombre": "Diego Alexis Sanchez Chavez",
            "municipio": "",
            "direccion": "",
            "edad": "",
            "correo": "",
            "telefono": "56 4837 5065",
            "programa": "Pueblos Mágicos"
        },
        {
            "nombre": "Dulce Arizbeth Mondragón Ramírez",
            "municipio": "Donato Guerra",
            "direccion": "San Agustín de las Palmas S/N Municipio de Donato Guerra.",
            "edad": "29",
            "correo": "dulce15ramirez21@gmail.com",
            "telefono": "7201369716",
            "programa": "Pueblos con Encanto"
        },
        {
            "nombre": "Edilberto Ricardo Sanchez Ocampo",
            "municipio": "Ixtapan de la Sal",
            "direccion": "",
            "edad": "",
            "correo": "sanchezocampoedilbertoricardo@gmail.com",
            "telefono": "722 204 7441",
            "programa": "Pueblos Mágicos"
        },
        {
            "nombre": "Eduardo Gomez Montaño",
            "municipio": "San Mateo Atenco",
            "direccion": "",
            "edad": "",
            "correo": "fiestaytradicionmetepec@gmail.com",
            "telefono": "722 417 6291",
            "programa": "Pueblos Mágicos"
        },
        {
            "nombre": "Eduardo Jorge Alcantara",
            "municipio": "Ozumba",
            "direccion": "Nicolas Bravo #25",
            "edad": "31",
            "correo": "",
            "telefono": "",
            "programa": "Pueblos con Encanto"
        },
        {
            "nombre": "Edwin Misrahim Rosas Olvera",
            "municipio": "Tepotzotlan",
            "direccion": "",
            "edad": "",
            "correo": "jhonson_rolvera@hotmail.com",
            "telefono": "56 1336 1740",
            "programa": "Pueblos Mágicos"
        },
        {
            "nombre": "Efrain Maximino Recillas Estrada",
            "municipio": "Coatepec Harinas",
            "direccion": "Calle Morelos num.33 primera de San Miguel",
            "edad": "39",
            "correo": "efrainrecillas882@gmail.com",
            "telefono": "7221756803",
            "programa": "Pueblos con Encanto"
        },
        {
            "nombre": "Eliezer Iván Martínez Alcántara",
            "municipio": "Jocotitlán",
            "direccion": "Bo. De Boyecha, Santiago Yeche",
            "edad": "36",
            "correo": "eliezerivanmartinez@gmail.com",
            "telefono": "7121341142",
            "programa": "Pueblos con Encanto"
        },
        {
            "nombre": "Elizabeth Hernández Carbajal",
            "municipio": "Temascaltepec",
            "direccion": "Estancia de Tequesquipan S/N Loc Estancia de Tequesquipan",
            "edad": "26",
            "correo": "elizahernandes26@yahoo.com",
            "telefono": "7227922883",
            "programa": "Pueblos con Encanto"
        },
        {
            "nombre": "Emmanuel Alcantara Reyes",
            "municipio": "Villa del carbon",
            "direccion": "",
            "edad": "",
            "correo": "emal290591@gmail.com",
            "telefono": "55 7478 4912",
            "programa": "Pueblos Mágicos"
        },
        {
            "nombre": "Emmanuel Esquivel Corona",
            "municipio": "Zinacantepec",
            "direccion": "Calle Insurgentes s/n San Cristobal Tecolit, San Miguel.",
            "edad": "30",
            "correo": "ema313@hotmail.com",
            "telefono": "7224640239",
            "programa": "Pueblos con Encanto"
        },
        {
            "nombre": "Emmanuel Sanchez Morales",
            "municipio": "Nopaltepec",
            "direccion": "San Felipe teotitlán Calle Nezahualcoyotl, s/n barrio tlaxixilco, Nopaltepec.",
            "edad": "30",
            "correo": "",
            "telefono": "5573116442",
            "programa": "Pueblos con Encanto"
        },
        {
            "nombre": "Esteban Ernesto Reyes Lopez",
            "municipio": "Tepotzotlan",
            "direccion": "",
            "edad": "",
            "correo": "reyeslopezestebanernesto8@gmail.com",
            "telefono": "55 6165 0553",
            "programa": "Pueblos Mágicos"
        },
        {
            "nombre": "Esther Nohemi Santiago Resendis",
            "municipio": "Tenancingo",
            "direccion": "",
            "edad": "",
            "correo": "mimi9323@hotmail.com",
            "telefono": "729 346 7162",
            "programa": "Pueblos Mágicos"
        },
        {
            "nombre": "Evelyn Lucero Vázquez Segura",
            "municipio": "Tenango del Valle",
            "direccion": "9na cerrada de Zaragoza #113, San Pedro Zictepec",
            "edad": "22",
            "correo": "evelynsegura104@gmail.com",
            "telefono": "5653303020",
            "programa": "Pueblos con Encanto"
        },
        {
            "nombre": "Eytan Noe Rebollar Diaz",
            "municipio": "Valle de Bravo",
            "direccion": "",
            "edad": "",
            "correo": "eytan.rd@gmail.com",
            "telefono": "722 230 2540",
            "programa": "Pueblos Mágicos"
        },
        {
            "nombre": "Ezequiel Peña Sanchez",
            "municipio": "Malinalco",
            "direccion": "",
            "edad": "",
            "correo": "penaezequiel032@gmail.com",
            "telefono": "7224194918",
            "programa": "Pueblos Mágicos"
        },
        {
            "nombre": "Felix Gabriel Narvaez Rodriguez",
            "municipio": "Tenango del Valle",
            "direccion": "",
            "edad": "",
            "correo": "gabonarv@hotmail.com",
            "telefono": "722 381 3259",
            "programa": "Pueblos Mágicos"
        },
        {
            "nombre": "Fátima Castañeda Retama",
            "municipio": "Almoloya de Juárez",
            "direccion": "",
            "edad": "",
            "correo": "fatycr010533@gmail.com",
            "telefono": "722 354 5601",
            "programa": "Pueblos Mágicos"
        },
        {
            "nombre": "Galicio Rosario Flores",
            "municipio": "Amanalco",
            "direccion": "Domicilio conocido, San Miguel Tenextepec, primera sección, Amanalco",
            "edad": "36",
            "correo": "lem.galicio23@gmail.com",
            "telefono": "729 95 63 771",
            "programa": "Pueblos con Encanto"
        },
        {
            "nombre": "German Flores Alfaro",
            "municipio": "Otumba",
            "direccion": "",
            "edad": "",
            "correo": "german.flores0019@gmail.com",
            "telefono": "771 7010443",
            "programa": "Pueblos Mágicos"
        },
        {
            "nombre": "Gildardo Duran Cortes",
            "municipio": "Zinacantepec",
            "direccion": "",
            "edad": "",
            "correo": "gil.durco@gmail.com",
            "telefono": "722 533 2498",
            "programa": "Pueblos Mágicos"
        },
        {
            "nombre": "Hector Guzman Gutierrez",
            "municipio": "San martin de las piramides",
            "direccion": "",
            "edad": "",
            "correo": "hector.nahual@gmail.com",
            "telefono": "55 4829 4885",
            "programa": "Pueblos Mágicos"
        },
        {
            "nombre": "Ines Hernandez Hernandez",
            "municipio": "Metepec",
            "direccion": "",
            "edad": "",
            "correo": "ineshdez69@gmail.com",
            "telefono": "5561116841",
            "programa": "Pueblos Mágicos"
        },
        {
            "nombre": "Irma González Guadarrama",
            "municipio": "San Felipe del Progreso",
            "direccion": "Villa de San Pedro el Alto, San Felipe del Progreso S/N",
            "edad": "55",
            "correo": "irmagg2870@gmail.com",
            "telefono": "7221388129",
            "programa": "Pueblos con Encanto"
        },
        {
            "nombre": "Jaskara Ailin Solis Magaña",
            "municipio": "Jilotepec",
            "direccion": "",
            "edad": "",
            "correo": "ailinma62@gmail.com",
            "telefono": "55 6165 8386",
            "programa": "Pueblos Mágicos"
        },
        {
            "nombre": "Javier Delgado Palma",
            "municipio": "Temoaya",
            "direccion": "Jiquipilco el viejo centro, Privada Palenque S/N.",
            "edad": "45",
            "correo": "angeljesusdelgado.o@gmail.com",
            "telefono": "7223507387",
            "programa": "Pueblos con Encanto"
        },
        {
            "nombre": "Jazmin Jorge Álcantara",
            "municipio": "Ozumba",
            "direccion": "Calle Jimenez #23 Barrio del coyote, Ozumba",
            "edad": "17",
            "correo": "jazminja02@gmail.com.com",
            "telefono": "5550567198",
            "programa": "Pueblos con Encanto"
        },
        {
            "nombre": "Jennifer Marin Martínez Delgado",
            "municipio": "Donato Guerra",
            "direccion": "Santiago Huitlapaltepec",
            "edad": "22",
            "correo": "yenni2002xtzt271@gmail.com",
            "telefono": "7151356278",
            "programa": "Pueblos con Encanto"
        },
        {
            "nombre": "Jessica Alejandra Ávila Fabela",
            "municipio": "Zinacantepec",
            "direccion": "Calle Pipila 206, Barrio de San Miguel, municipio de Zinacantepec",
            "edad": "37",
            "correo": "jessifabe09@gmail.com",
            "telefono": "7228487334",
            "programa": "Pueblos con Encanto"
        },
        {
            "nombre": "Jessica Jaqueline Piña Hernández",
            "municipio": "Tenango del Valle",
            "direccion": "Cerrada del Carmen #12, Tenango del Valle, Mexico.",
            "edad": "23",
            "correo": "7225jeh04@gmail.com",
            "telefono": "5631606437",
            "programa": "Pueblos con Encanto"
        },
        {
            "nombre": "Jesus Antonio Ruiz Guzman",
            "municipio": "Aculco",
            "direccion": "",
            "edad": "",
            "correo": "jesusantoniorg11@gmail.com",
            "telefono": "729 283 1486",
            "programa": "Pueblos Mágicos"
        },
        {
            "nombre": "Jhonathan Braulio Velasquez Miranda",
            "municipio": "Villa del carbon",
            "direccion": "",
            "edad": "",
            "correo": "jhonatan.velmir@gmail.com",
            "telefono": "55 8228 3620",
            "programa": "Pueblos Mágicos"
        },
        {
            "nombre": "Jonathan Galicia Eliseo",
            "municipio": "Axapusco",
            "direccion": "Calle las Palmas s/n col. San Bartolo Alto Axapusco",
            "edad": "34",
            "correo": "teotihuacansubterraneo@gmail.com",
            "telefono": "5587422513",
            "programa": "Pueblos con Encanto"
        },
        {
            "nombre": "Jorge Caballero Montiel",
            "municipio": "San martin de las piramides",
            "direccion": "",
            "edad": "",
            "correo": "jorgecaballeromontiel@gmail.com",
            "telefono": "55 5009 5067",
            "programa": "Pueblos Mágicos"
        },
        {
            "nombre": "Jose Antonio Maturano Orozco",
            "municipio": "Tonatico",
            "direccion": "",
            "edad": "",
            "correo": "antoniomaturano09@gmail.com",
            "telefono": "722 154 6083",
            "programa": "Pueblos Mágicos"
        },
        {
            "nombre": "Jose Juan Gil Huerta",
            "municipio": "Otumba",
            "direccion": "",
            "edad": "",
            "correo": "JOSEJGH.UAM@GMAIL.COM",
            "telefono": "55 4083 7155",
            "programa": "Pueblos Mágicos"
        },
        {
            "nombre": "Jose Luis Diaz Gonzalez",
            "municipio": "Tonatico",
            "direccion": "",
            "edad": "",
            "correo": "joludigo1974@gmail.com",
            "telefono": "722 692 5992",
            "programa": "Pueblos Mágicos"
        },
        {
            "nombre": "José Daniel Cervantes Franco",
            "municipio": "Lerma",
            "direccion": "Av. California 13, Santa María Tlalmimilolpan, Lerma",
            "edad": "26",
            "correo": "dani0511999@gmail.com",
            "telefono": "7225352288",
            "programa": "Pueblos con Encanto"
        },
        {
            "nombre": "José Felix Flores Morales",
            "municipio": "San Felipe del Progreso",
            "direccion": "Villa de san Pedro el alto municipio de san Felipe del Progreso",
            "edad": "40",
            "correo": "leo380072@gmail.com",
            "telefono": "5585366642",
            "programa": "Pueblos con Encanto"
        },
        {
            "nombre": "Juan Antonio Michua Chagre",
            "municipio": "Malinalco",
            "direccion": "",
            "edad": "",
            "correo": "antonio.chagre567@gmail.com",
            "telefono": "722 710 0456",
            "programa": "Pueblos Mágicos"
        },
        {
            "nombre": "Juan Carlos Martinez Fabela",
            "municipio": "Metepec",
            "direccion": "",
            "edad": "",
            "correo": "jc73.mtzfb@gmail.com",
            "telefono": "7224350099",
            "programa": "Pueblos Mágicos"
        },
        {
            "nombre": "Julio Cesar Rios Rodriguez",
            "municipio": "Tonatico",
            "direccion": "",
            "edad": "",
            "correo": "jc3044498@gmail.com",
            "telefono": "722 627 7217",
            "programa": "Pueblos Mágicos"
        },
        {
            "nombre": "Karina Cruz Francisco",
            "municipio": "Villa del carbon",
            "direccion": "",
            "edad": "",
            "correo": "karinafrancisco003@gmail.com",
            "telefono": "56 3400 9194",
            "programa": "Pueblos Mágicos"
        },
        {
            "nombre": "Leticia Poblano Ceballos",
            "municipio": "Zinacantepec",
            "direccion": "La Magdalena SN Barrio de México, Zinacantepec",
            "edad": "32",
            "correo": "poce57@gmail.com",
            "telefono": "7224616815",
            "programa": "Pueblos con Encanto"
        },
        {
            "nombre": "Linda Karen López Saucedo",
            "municipio": "Acolman",
            "direccion": "Calle Zaragoza N18 Col. San Bartolo Acolman 55880.",
            "edad": "32",
            "correo": "lindasaucedo0122@gmail.com",
            "telefono": "5547651920",
            "programa": "Pueblos con Encanto"
        },
        {
            "nombre": "Luesly Cinthia Andrés Granados",
            "municipio": "Aculco",
            "direccion": "",
            "edad": "",
            "correo": "andreslueslycinthia@gmail.com",
            "telefono": "56 4222 9245",
            "programa": "Pueblos Mágicos"
        },
        {
            "nombre": "Luis Miguel Cruz Martínez",
            "municipio": "Polotitlan",
            "direccion": "Calle 16 de sep número 29 A",
            "edad": "25",
            "correo": "mikichoklet@gmail.com",
            "telefono": "5514781462",
            "programa": "Pueblos con Encanto"
        },
        {
            "nombre": "Ma. Del Rosario Jimenez Vera",
            "municipio": "Malinalco",
            "direccion": "",
            "edad": "",
            "correo": "patojimenez811@gmail.com",
            "telefono": "722 868 6000",
            "programa": "Pueblos Mágicos"
        },
        {
            "nombre": "Marco Antonio Geronimo Salgado",
            "municipio": "Ixtapan de la Sal",
            "direccion": "",
            "edad": "",
            "correo": "marcosalg.2005@gmail.com",
            "telefono": "722 157 2764",
            "programa": "Pueblos Mágicos"
        },
        {
            "nombre": "Maria del Carmen Santiago Neri",
            "municipio": "Tepotzotlan",
            "direccion": "",
            "edad": "",
            "correo": "kar-kfe@hotmail.com",
            "telefono": "55 1386 4109",
            "programa": "Pueblos Mágicos"
        },
        {
            "nombre": "Maria Giselle Mendoza Castillo",
            "municipio": "Amecameca",
            "direccion": "Calle Ignacio Allende #37, AMECAMECA",
            "edad": "41",
            "correo": "giskasmc@hotmail.com",
            "telefono": "5521848982",
            "programa": "Pueblos con Encanto"
        },
        {
            "nombre": "Maria Marlen Hernandez Hernandez",
            "municipio": "Temascaltepec",
            "direccion": "Estancia de Tequesquipan s/n loc Estancia de Tequesquipan",
            "edad": "26",
            "correo": "mhernandezh019@gmail.com",
            "telefono": "7676710879",
            "programa": "Pueblos con Encanto"
        },
        {
            "nombre": "Mariana Arcos Ireta",
            "municipio": "Papalotla",
            "direccion": "Callejón de los Olivos s/n, Barrio Chimalpa Papalotla",
            "edad": "24",
            "correo": "arcosm305@gmail.com",
            "telefono": "5951221178",
            "programa": "Pueblos con Encanto"
        },
        {
            "nombre": "Martha Gonzalez Monroy",
            "municipio": "Tepotzotlan",
            "direccion": "",
            "edad": "",
            "correo": "march160593@gmail.com",
            "telefono": "5529590927",
            "programa": "Pueblos Mágicos"
        },
        {
            "nombre": "María Gabriela Díaz Arrendondo",
            "municipio": "Coatepec Harinas",
            "direccion": "Benito Juárez no. 14 barrio primera de San Miguel, Coatepec de Harinas.",
            "edad": "42",
            "correo": "gabemixoye85@gmail.com",
            "telefono": "7221684495",
            "programa": "Pueblos con Encanto"
        },
        {
            "nombre": "Melvin Antonio Gómez Molina",
            "municipio": "Donato Guerra",
            "direccion": "San Agustin de las Palmas Donato Guerra",
            "edad": "19",
            "correo": "melvinmolinaff@gmail.com",
            "telefono": "7229051743",
            "programa": "Pueblos con Encanto"
        },
        {
            "nombre": "Miguel Alonso Cano Camberos",
            "municipio": "Polotitlan",
            "direccion": "Taxhie, Polotitlán",
            "edad": "34",
            "correo": "mig.fdsa@gmail.com",
            "telefono": "5619855318",
            "programa": "Pueblos con Encanto"
        },
        {
            "nombre": "Miguel Ángel Coronilla Rodriguez",
            "municipio": "Tepetlixpa",
            "direccion": "cto sor Juana I de la cruz sin número Nepantla delegación de Tepetlixpa",
            "edad": "31",
            "correo": "coronillamiguel2@gmail.com",
            "telefono": "5540460322",
            "programa": "Pueblos con Encanto"
        },
        {
            "nombre": "Mónica Romero Ortiz",
            "municipio": "Teotihuacan",
            "direccion": "",
            "edad": "",
            "correo": "monyromeo9@gmail.com",
            "telefono": "5538363486",
            "programa": "Pueblos Mágicos"
        },
        {
            "nombre": "Narda Pioquinto López",
            "municipio": "Amanalco",
            "direccion": "San Sebastian Chico, segunda sección, Amanalco",
            "edad": "21",
            "correo": "pioquintonarda@gmail.com",
            "telefono": "7228506251",
            "programa": "Pueblos con Encanto"
        },
        {
            "nombre": "Neftali Jimenez Vera",
            "municipio": "Malinalco",
            "direccion": "",
            "edad": "",
            "correo": "neftaly654@gmail.com",
            "telefono": "722 108 2880",
            "programa": "Pueblos Mágicos"
        },
        {
            "nombre": "Raul Lopez Noguez",
            "municipio": "Jilotepec",
            "direccion": "",
            "edad": "",
            "correo": "raullaburbujadexcani@gmail.com",
            "telefono": "55 3466 9058",
            "programa": "Pueblos Mágicos"
        },
        {
            "nombre": "Ricardo Zeferino Espindola Dominguez",
            "municipio": "Ixtapan de la Sal",
            "direccion": "",
            "edad": "",
            "correo": "espindolazefe@gmail.com",
            "telefono": "722 394 0374",
            "programa": "Pueblos Mágicos"
        },
        {
            "nombre": "Ricardo Úlises Hinojosa de Jesús",
            "municipio": "Jocotitlán",
            "direccion": "Loc Zacualpan S/N 50736, jocotitlán",
            "edad": "28",
            "correo": "ricardoulis25@gmail.com",
            "telefono": "7221063330",
            "programa": "Pueblos con Encanto"
        },
        {
            "nombre": "Rubí Sánchez Ortiz",
            "municipio": "San Felipe del Progreso",
            "direccion": "El Tunal San Felipe del Progreso S/N",
            "edad": "31",
            "correo": "sortizrubi@gmail.com",
            "telefono": "7122166917",
            "programa": "Pueblos con Encanto"
        },
        {
            "nombre": "Salvador Hernandez Hernandez",
            "municipio": "Teotihuacan",
            "direccion": "",
            "edad": "",
            "correo": "panda.yutuber@gmail.com",
            "telefono": "55 7890 4656",
            "programa": "Pueblos Mágicos"
        },
        {
            "nombre": "Sergio Segura González",
            "municipio": "Temoaya",
            "direccion": "Calle Lázaro Cárdenas, Molino Abajo, Temoya",
            "edad": "45",
            "correo": "segurase1980@gmail.com",
            "telefono": "7221025413",
            "programa": "Pueblos con Encanto"
        },
        {
            "nombre": "Tania Citlalli Martínez Estrada",
            "municipio": "Amecameca",
            "direccion": "Camino a Zoyatzingo N. 2 San Diego Huehuecalco, Amecameca",
            "edad": "36",
            "correo": "desnivel89@gmail.com",
            "telefono": "5573858793",
            "programa": "Pueblos con Encanto"
        },
        {
            "nombre": "Ulises Jorge Flores",
            "municipio": "Ozumba",
            "direccion": "Calle Jimenez #53, Ozumba",
            "edad": "50",
            "correo": "",
            "telefono": "",
            "programa": "Pueblos con Encanto"
        },
        {
            "nombre": "Ximena Rodriguez Garcia",
            "municipio": "Jilotepec",
            "direccion": "",
            "edad": "",
            "correo": "rodriguezximena130@gmail.com",
            "telefono": "729 472 4745",
            "programa": "Pueblos Mágicos"
        },
        {
            "nombre": "Xochitl Lizbeth Hernandez Huerta",
            "municipio": "Tepetlaoxtoc",
            "direccion": "Emiliano Zapata 3 Santo tómas Apipihuasco, Tepetlaoxtoc",
            "edad": "43",
            "correo": "xochitllizbethhernandez@gmail.com",
            "telefono": "5531211081",
            "programa": "Pueblos con Encanto"
        },
        {
            "nombre": "Zaira Fabiola Ascencio Mirón",
            "municipio": "San martin de las piramides",
            "direccion": "",
            "edad": "",
            "correo": "loscaminosdelnahual@gmail.com",
            "telefono": "55 6409 7349",
            "programa": "Pueblos Mágicos"
        },
        {
            "nombre": "Áaron Covarrubias Cuellar",
            "municipio": "Amecameca",
            "direccion": "Calle Nicolás Bravo No. 146, Esquina con Ignacio Allende, Amecameca",
            "edad": "52",
            "correo": "noraa1973@yahoo.com",
            "telefono": "55 8572 5257",
            "programa": "Pueblos con Encanto"
        },
        {
            "nombre": "Ángel Gamaliel Vargas García",
            "municipio": "Isidro Fabela",
            "direccion": "Avenida del Trabajo 1, Isidro Fabela",
            "edad": "31",
            "correo": "gamalielvargasgarcia@gmail.com",
            "telefono": "5521964072",
            "programa": "Pueblos con Encanto"
        }
    ]

    resultado = coleccion.insert_many(participantes_masivos)
    print(f"¡Éxito! Se insertaron {len(resultado.inserted_ids)} registros.")

except Exception as e:
    print(f"Error: {e}")
