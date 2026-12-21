# ThinkPad Light · Omarchy

[English](README.md) · [Dark](https://github.com/kapatych-be/omarchy-thinkpad-theme) · [Extras](https://github.com/kapatych-be/omarchy-thinkpad-extras) · [Галерея обоев](docs/wallpapers.jpg)

Тёплый бумажный фон, графитовый текст и красный акцент TrackPoint. Все 14 иллюстраций имеют парную версию с тем же именем в соседней теме.

![ThinkPad Light · Omarchy](preview.png)

## Установка

Проверено на Omarchy 4.6.1 и ThinkPad T14 Gen 1. Тема работает без специальных виджетов и не требует ноутбука ThinkPad.

> Сначала сохраните свои изменения. Установщик Omarchy заменяет существующий каталог `~/.config/omarchy/themes/thinkpad-light/`.

```bash
omarchy theme install https://github.com/kapatych-be/omarchy-thinkpad-light-theme.git
```

Вернуться к этой теме и сменить обои

```bash
omarchy theme set thinkpad-light
omarchy theme bg next
```

## Что меняется

- [colors.toml](colors.toml) — Палитра для терминалов, Neovim, btop и VS Code. Конфигурации генерирует Omarchy.
- [shell.toml](shell.toml) — Графитовое выделение, красные метки меню и уведомлений, тонкая линия под паролем.
- [backgrounds/](backgrounds/) — 14 иллюстраций, созданных с помощью ИИ и увеличенных с 1672 × 941 до 1920 × 1080.
- Монитор, расширенная блокировка, курсоры и виджеты устанавливаются отдельно. [Extras](https://github.com/kapatych-be/omarchy-thinkpad-extras)

| Фон | Текст | Акцент | Выделение | Приглушённый |
| --- | --- | --- | --- | --- |
| `#f4f4f2` | `#181a1f` | `#c62828` | `#bcc3cd` | `#626a76` |

## Тема в работе

На обложке — файл `colors.toml` в Neovim с подсветкой Aether на фоне Office. Ниже — терминал Foot с палитрой темы на фоне Pixel Room. Оба кадра сняты в отдельном сеансе Sway с конфигурациями приложений из Omarchy.

![Палитра ThinkPad в Foot на фоне Pixel Room](docs/terminal.jpg)

**Экран блокировки с обоями Coffee** · Для такого размещения часов нужен [ThinkPad Extras](https://github.com/kapatych-be/omarchy-thinkpad-extras).

![Предпросмотр блокировки Quickshell на фоне Coffee](docs/lock.jpg)

## Иллюстрации

![ThinkPad Light — Coffee, Pixel Room, Fuji](docs/highlights.jpg)

[Все 14 фонов с именами файлов](docs/wallpapers.jpg)

## Удаление

Сначала выберите другую установленную тему, затем выполните

```bash
omarchy theme remove thinkpad-light
```

Независимая тема сообщества. Проект не связан с Lenovo или IBM. Технические рисунки декоративные. [MIT](LICENSE) · [Omarchy](https://github.com/omacom/omarchy) · [Changelog](CHANGELOG.md)

Проверка · `python3 check.py` и `omarchy agent look theme "$PWD"`
