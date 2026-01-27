import pandas as pd
from database import SessionLocal, engine
from models import Base, MicrodadosCenso
from utils.log import logger


def carregar_dados():
    logger.info("Criando tabelas no banco de dados (se não existirem)...")
    Base.metadata.create_all(bind=engine)

    session = SessionLocal()

    anos = [2022, 2023, 2024]

    for ano in anos:
        try:
            caminho_csv = f"data/microdados_ed_basica_{ano}.csv"
            logger.info(f"Carregando arquivo: {caminho_csv}")

            df = pd.read_csv(
                caminho_csv,
                sep=";",
                encoding="latin-1",
                low_memory=False
            )

            # Padronizar nomes das colunas
            df.columns = [col.lower() for col in df.columns]

            # Garantir colunas que não existem em todos os anos
            colunas_opcionais = [
                "qt_mat_zr_na",
                "qt_mat_zr_rur",
                "qt_mat_zr_urb"
            ]

            for col in colunas_opcionais:
                if col not in df.columns:
                    df[col] = 0

            # Substituir NaN por 0 nas colunas numéricas
            colunas_matriculas = [
                "qt_mat_bas",
                "qt_mat_prof",
                "qt_mat_eja",
                "qt_mat_esp",
                "qt_mat_fund",
                "qt_mat_inf",
                "qt_mat_med",
                "qt_mat_zr_na",
                "qt_mat_zr_rur",
                "qt_mat_zr_urb",
            ]

            for col in colunas_matriculas:
                if col in df.columns:
                    df[col] = df[col].fillna(0)

            # Calcular QT_MAT_TOTAL (obrigatório na carga)
            df["qt_mat_total"] = (
                df["qt_mat_bas"] +
                df["qt_mat_prof"] +
                df["qt_mat_eja"] +
                df["qt_mat_esp"] +
                df["qt_mat_fund"] +
                df["qt_mat_inf"] +
                df["qt_mat_med"]
            )

            registros = []

            for _, row in df.iterrows():
                registros.append(
                    MicrodadosCenso(
                        co_entidade=row.get("co_entidade"),
                        no_entidade=row.get("no_entidade"),
                        nu_ano_censo=row.get("nu_ano_censo"),
                        co_regiao=row.get("co_regiao"),
                        no_regiao=row.get("no_regiao"),
                        co_uf=row.get("co_uf"),
                        sg_uf=row.get("sg_uf"),
                        no_uf=row.get("no_uf"),
                        co_municipio=row.get("co_municipio"),
                        no_municipio=row.get("no_municipio"),
                        co_mesorregiao=row.get("co_mesorregiao"),
                        no_mesorregiao=row.get("no_mesorregiao"),
                        co_microrregiao=row.get("co_microrregiao"),
                        no_microrregiao=row.get("no_microrregiao"),
                        qt_mat_bas=row.get("qt_mat_bas"),
                        qt_mat_prof=row.get("qt_mat_prof"),
                        qt_mat_eja=row.get("qt_mat_eja"),
                        qt_mat_esp=row.get("qt_mat_esp"),
                        qt_mat_fund=row.get("qt_mat_fund"),
                        qt_mat_inf=row.get("qt_mat_inf"),
                        qt_mat_med=row.get("qt_mat_med"),
                        qt_mat_zr_na=row.get("qt_mat_zr_na"),
                        qt_mat_zr_rur=row.get("qt_mat_zr_rur"),
                        qt_mat_zr_urb=row.get("qt_mat_zr_urb"),
                        qt_mat_total=row.get("qt_mat_total"),
                    )
                )

            session.bulk_save_objects(registros)
            session.commit()

            logger.info(f"Dados do ano {ano} carregados com sucesso!")

        except Exception as e:
            session.rollback()
            logger.error(f"Erro ao carregar dados do ano {ano}: {e}")

    session.close()
    logger.info("Carga finalizada com sucesso.")


if __name__ == "__main__":
    carregar_dados()
