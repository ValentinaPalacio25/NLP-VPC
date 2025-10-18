import pandas as pd

from src.data.text_utils import (
    clean_name,
    collapse_spaces,
    extract_city,
    extract_emails,
    extract_hashtags,
    extract_mentions,
    extract_size,
    extract_urls,
    normalize_id,
    normalize_yesno,
    parse_price,
    remove_accents,
    remove_emojis,
    remove_punctuation,
    trim_lower,
)

# Recrear DataFrames (copiados del notebook)
df_texto = pd.DataFrame(
    {
        "texto": [
            "  ¡Hola Mundo!!!  Esto es   un EJEMPLO: visita https://miweb.com  #DataScience  :)  ",
            "Pandas > numpy? 🤔  Email: persona@example.com   ",
            "Me gusta el café colombiano; es buenísimo!!! #Café #Colombia @juan",
            "Oferta!!! 3x2 en jabón líquido 500ml - CÓDIGO: A-123",
            "      TABLAS\t, \n espacios   y saltos de línea.\r\n",
            "Teléfono: (57) 300-123-45-67; Whatsapp +57 300 222 33 44",
            "Dirección: Cll 10 # 5-20; Medellín. Barrio: La América",
            "Emoji test: 😀🙌🏽🏳️‍🌈, símbolos ©®™ y otros…",
        ]
    }
)

df_tweets = pd.DataFrame(
    {
        "tweet": [
            "RT @maria: Nuevo post en el blog -> http://blog.com/post?id=45 #nlp #python",
            "¡Me encanta Pandas! #datos #Python https://example.org @data_science 😊",
            "Probando cosas en Jupyter... sin link ni hashtag",
            "@juan y @ana lanzaron curso de NLP en https://cursos.ai #nlp #ml",
            "¿Pandas o Polars? debátanlo aquí 👉 https://foro.com #data",
        ]
    }
)

df_productos = pd.DataFrame(
    {
        "producto": [
            "Camisa talla M",
            "Pantalón-XL",
            "Zapato, Talla: 42",
            "Blusa s",
            "Medias 10-12",
            "Polo Talla l",
            "Vestido - 36",
            "Sombrero (talla Única)",
        ],
        "precio": [
            "$1.234,50",
            "USD 45",
            "30,00 €",
            "25.000",
            "$ 0",
            "S/. 120.90",
            "COP 9.990",
            "AR$ 2.550,00",
        ],
    }
)

df_personas = pd.DataFrame(
    {
        "nombre": [
            "ana María LOPEZ",
            "Juan  perez",
            "Ñandú   Gómez",
            "Miguel (Soporte)",
            "  MÓNICA de la CRUZ  ",
            "luis-delgado",
        ],
        "categoria": ["Sí", "si", "SI ", "No", "—", None],
        "direccion": [
            "Calle 45 # 12-34, Bogotá",
            "Av. Siempre Viva 742 - Lima",
            "Cll. 10 No. 5-20 Medellín",
            "Cra 7a # 45-60, Bogotá",
            "Av. 9 #12-34  Cali",
            "Av. Insurgentes Sur 1234, CDMX",
        ],
        "id_raw": [
            "abc-0001",
            "abc 001",
            "ABC0002",
            "Abc_003",
            "abc-00004",
            "ABC-0005",
        ],
    }
)


def apply_demo():
    # df_texto
    df_texto["texto_min"] = df_texto["texto"].apply(trim_lower)
    df_texto["texto_trim"] = df_texto["texto"].apply(collapse_spaces)
    df_texto["texto_sin_acentos"] = df_texto["texto"].apply(remove_accents)
    df_texto["texto_sin_emoji"] = df_texto["texto"].apply(remove_emojis)
    df_texto["emails"] = df_texto["texto"].apply(extract_emails)
    df_texto["urls"] = df_texto["texto"].apply(extract_urls)

    print("\n=== df_texto muestra ===")
    print(
        df_texto[["texto", "texto_min", "texto_trim", "emails", "urls"]]
        .head()
        .to_string(index=False)
    )

    # df_tweets
    df_tweets["hashtags"] = df_tweets["tweet"].apply(extract_hashtags)
    df_tweets["mentions"] = df_tweets["tweet"].apply(extract_mentions)
    df_tweets["urls"] = df_tweets["tweet"].apply(extract_urls)
    df_tweets["es_rt"] = df_tweets["tweet"].str.startswith("RT")
    df_tweets["tweet_sin_rt"] = df_tweets["tweet"].str.replace(
        r"^RT\s+@\w+:\s*", "", regex=True
    )
    df_tweets["tweet_limpio"] = df_tweets["tweet"].apply(
        lambda s: collapse_spaces(remove_punctuation(remove_emojis(s.lower())))
    )

    print("\n=== df_tweets muestra ===")
    print(
        df_tweets[
            ["tweet", "hashtags", "mentions", "urls", "es_rt", "tweet_limpio"]
        ].to_string(index=False)
    )

    # df_productos
    df_productos[["talla_std", "talla_num"]] = df_productos["producto"].apply(
        lambda s: pd.Series(extract_size(s))
    )
    df_productos["precio_num"] = df_productos["precio"].apply(parse_price)

    print("\n=== df_productos muestra ===")
    print(df_productos.to_string(index=False))

    # df_personas
    df_personas["nombre_limpio"] = df_personas["nombre"].apply(clean_name)
    df_personas["categoria_bool"] = df_personas["categoria"].apply(normalize_yesno)
    df_personas[["id_norm", "id_valido"]] = df_personas["id_raw"].apply(
        lambda s: pd.Series(normalize_id(s))
    )
    df_personas["ciudad"] = df_personas["direccion"].apply(extract_city)

    print("\n=== df_personas muestra ===")
    print(df_personas.to_string(index=False))


if __name__ == "__main__":
    apply_demo()
