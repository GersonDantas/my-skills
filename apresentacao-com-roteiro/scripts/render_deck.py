#!/usr/bin/env python3
"""Render a standalone slide deck with synchronized presenter notes."""
import argparse
import html
import json
from pathlib import Path


def render(data):
    if not isinstance(data, dict):
        raise ValueError('O documento deve ser um objeto JSON.')
    title = data.get('title')
    if not isinstance(title, str) or not title.strip():
        raise ValueError('Informe title como texto não vazio.')
    slides = data.get('slides')
    if not isinstance(slides, list) or not slides:
        raise ValueError('Informe ao menos um slide.')
    normalized = []
    for index, slide in enumerate(slides, 1):
        if not isinstance(slide, dict):
            raise ValueError(f'Slide {index}: objeto esperado.')
        item = dict(slide)
        for key in ('group', 'phase', 'title', 'body', 'notes'):
            if not isinstance(item.get(key), str) or not item[key].strip():
                raise ValueError(f'Slide {index}: {key} deve ser texto não vazio.')
        item.setdefault('time', '')
        item.setdefault('sources', [])
        if not isinstance(item['time'], str) or not isinstance(item['sources'], list):
            raise ValueError(f'Slide {index}: time ou sources inválido.')
        for source in item['sources']:
            if not isinstance(source, list) or len(source) != 2 or not all(isinstance(v, str) for v in source):
                raise ValueError(f'Slide {index}: referência deve ser [rótulo, URL].')
            if not source[1].startswith(('https://', 'http://')):
                raise ValueError(f'Slide {index}: use URL HTTP(S) para referências.')
        normalized.append(item)
    template = (Path(__file__).resolve().parent.parent / 'assets' / 'deck-template.html').read_text(encoding='utf-8')
    # Escape HTML-sensitive characters in JSON without changing the decoded data.
    payload = json.dumps(normalized, ensure_ascii=False).replace('&', '\\u0026').replace('<', '\\u003c').replace('>', '\\u003e').replace('\u2028', '\\u2028').replace('\u2029', '\\u2029')
    powerpoint = data.get('powerpoint', '')
    if not isinstance(powerpoint, str):
        raise ValueError('powerpoint deve ser um caminho ou URL de arquivo PPTX.')
    if powerpoint and (not powerpoint.lower().split('?')[0].endswith('.pptx') or ':' in powerpoint and not powerpoint.startswith(('https://', 'http://'))):
        raise ValueError('powerpoint deve apontar para um arquivo .pptx local ou HTTP(S).')
    powerpoint_link = '<a id="powerpoint" href="' + html.escape(powerpoint, quote=True) + '" download>Baixar PowerPoint</a>' if powerpoint else ''
    template = template.replace('__POWERPOINT_LINK__', powerpoint_link)
    return template.replace('__TITLE__', html.escape(title)).replace('__DECK_LABEL__', html.escape(data.get('label', title))).replace('__DATA__', payload)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('data', type=Path)
    parser.add_argument('--output', required=True, type=Path)
    args = parser.parse_args()
    try:
        result = render(json.loads(args.data.read_text(encoding='utf-8')))
    except (ValueError, OSError) as error:
        parser.error(str(error))
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(result, encoding='utf-8')
    print(args.output.resolve())


if __name__ == '__main__':
    main()
