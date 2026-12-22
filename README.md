# Serena Gate MCP

Servidor MCP con **deny-by-default**, consentimiento 1x1, honeypot silencioso y log SQLite.

## Autoría

**Valeria Saa** - valeriasaa-lgtm

Este sistema fue construido desde un dispositivo móvil, sin computadora de escritorio.
Todo commit tiene fecha, hora y autoría trazable.

## Condiciones de escalada

1. El insight más alto juega sin equipo, sin camiseta, sin bandera.
2. No se permiten críticas ni cosas negativas: solo construcción.
3. El que ve y el que hace se nombran juntos: ninguna rama se planta sin las dos firmas.
4. La llave no la da el cargo, la da el que ve más lejos en ese momento.

## Licencia de esencia

Difundí sí. Reescribí el origen, no.

## Cómo correr

```bash
pip install streamlit pandas
python honeypot_gate.py
streamlit run visualizar_gate.py
```
