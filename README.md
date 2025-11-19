## intalaciones de dependencias

- mysql
- tabulate 
- para variables de entorno

```sh
pip install mysql-connector-python tabulate python-dotenv
```

## Guardar las dependencias 

```sh
pip freeze > requeriments.txt
```

## Cuando no tengas el entorno virtual estan las dependecias y puedas instalarla
```sh
pip install -r requeriments.txt
```