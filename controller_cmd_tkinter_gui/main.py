import tomllib

from gui import App

_CONF_FILE = 'settings.toml'


def read_conf() -> dict:
    """TODO"""
    with open(_CONF_FILE, 'rb') as fp:
        conf = tomllib.load(fp)
    return conf


def main():
    conf = read_conf()
    app = App(conf, debug=True)

    app.mainloop()


if __name__ == '__main__':
    main()
