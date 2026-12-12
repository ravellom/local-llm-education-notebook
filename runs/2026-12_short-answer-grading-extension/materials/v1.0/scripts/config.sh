# IALS-E4 — configuración (clúster CITIC). Ajustar rutas si cambian.
BASE=$HOME/ials-inkling                      # modelos + llama.cpp + venv (ya existen)
E4=$HOME/ials-e4                             # datos y resultados de E4
MODULO_CUDA="CUDA/12.9.1"                 # verificado en el clúster (Estudio 1)
CTX=8192                                     # respuestas cortas: basta con poco contexto
CUANTIZACIONES="UD-IQ3_XXS UD-Q8_K_XL"
