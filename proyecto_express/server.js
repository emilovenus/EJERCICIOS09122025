// archivo: server.js

// Importamos las librerías necesarias:
// - express: para crear el servidor web.
// - mysql2: para conectarnos a una base de datos MySQL.
// - cors: para permitir peticiones desde otros orígenes (por ejemplo, desde tu archivo HTML local).
import express from 'express';
import mysql from 'mysql2';
import cors from 'cors';

// Creamos una instancia de Express (nuestro servidor web).
const app = express();

// Activamos CORS para que el navegador no bloquee las peticiones
// que vienen desde otro dominio o puerto (como un HTML abierto en tu PC).
app.use(cors());

// Configuramos los datos de conexión a MySQL.
const db = mysql.createConnection({
  host: 'localhost',        // Dirección del servidor MySQL (local en este caso)
  user: 'root',             // Usuario de la base de datos
  password: 'toor', // Contraseña del usuario
  database: 'base_de_datos' // Nombre de la base de datos que queremos usar
});

// Intentamos conectar a la base de datos MySQL.
db.connect(err => {
  if (err) {
    console.error('Error de conexión:', err);
    return; // Si hay error, detenemos aquí.
  }
  console.log('Conectado a MySQL'); // Si todo sale bien, mostramos un mensaje.
});

// Creamos una ruta GET en el servidor llamada "/usuarios".
// Cuando alguien visita http://localhost:3000/usuarios,
// se ejecutará esta función.
app.get('/usuarios', (req, res) => {
  // Hacemos una consulta SQL para obtener todos los registros de la tabla "usuarios".
  db.query('SELECT * FROM usuarios', (err, results) => {
    if (err) {
      // Si ocurre un error en la consulta, lo mostramos en consola
      // y respondemos al navegador con un error en formato JSON.
      console.error('Error en consulta:', err);
      res.status(500).json({ error: 'Error al consultar la base de datos' });
      return;
    }

    // Si la consulta fue exitosa, enviamos los resultados al navegador en formato JSON.
    res.json(results);
  });
});

// Iniciamos el servidor en el puerto 3000.
// Cuando esté listo, mostrará un mensaje en consola.
app.listen(3000, () => console.log('Servidor activo en http://localhost:3000'));