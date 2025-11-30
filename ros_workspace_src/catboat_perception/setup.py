from setuptools import setup

package_name = 'catboat_perception'

setup(
    name=package_name,
    version='0.1.0',
    packages=[],
    py_modules=[
        'perception_node',
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='Mazhar Ali',
    maintainer_email='mazhara94@yahoo.com',
    description='Perception nodes for Catboat-X',
    license='MIT',
    entry_points={
        'console_scripts': [
            'perception_node = perception_node:main',
        ],
    },
)
