from setuptools import setup

package_name = 'catboat_fake_sensors'

setup(
    name=package_name,
    version='0.1.0',
    packages=[],
    py_modules=[
        'fake_sensors_node',
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='Mazhar Ali',
    maintainer_email='mazhara94@yahoo.com',
    description='Fake sensor publishers for Catboat-X simulation',
    license='MIT',
    entry_points={
        'console_scripts': [
            'fake_sensors_node = fake_sensors_node:main',
        ],
    },
)
