import click

@click.command()
@click.argument('path', type=click.Path(exists=True))
#@click.option('--sort', '-s', is_flag=True)
def main(path):
    with open(path, 'r') as _f:
        print(_f.read())

if __name__ == '__main__':
    main()