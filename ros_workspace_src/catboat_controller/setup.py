from setuptools import setup

package_name = 'catboat_controller'

setup(
    name=package_name,
    version='0.1.0',
    packages=[],
    py_modules=[
        'mpc_controller',
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='Mazhar Ali',
    maintainer_email='mazhara94@yahoo.com',
    description='Controller nodes for Catboat-X',
    license='MIT',
    entry_points={
        'console_scripts': [
            'mpc_controller = mpc_controller:main',
        ],
    },
)
