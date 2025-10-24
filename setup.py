from setuptools import find_packages, setup

package_name = 'dynamic_nav'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='IRON CREEPER',
    maintainer_email='developer-contact@ironcreeper.com',
    description='Predictive and reactive obstacle avoidance using only a 2D lidar turtlebot4',
    license='Apache-2.0',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
        'console_scripts': [
            'dynamic_nav = dynamic_nav.dynamic_nav:main'
        ],
    },
)
