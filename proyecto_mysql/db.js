// archivo: db.js
import mysql from 'mysql2';

const conexion = mysql.createConnection({
  host: 'localhost',
  user: 'root',
  password: 'toor',
  database: 'base_de_datos'
});

conexion.connect(err => {
  if (err) {
    console.error('Error al conectar:', err);
    return;
  }
  console.log('Conexión exitosa a MySQL');
});

conexion.query('SELECT * FROM usuarios', (err, resultados) => {
  if (err) throw err;
  console.log(resultados);
});

conexion.end();