import os
from glob import glob
from setuptools import find_packages, setup

package_name = "super_maria_study_pkg"

setup(
    name=package_name,
    version="0.0.0",
    packages=find_packages(exclude=["test"]),
    data_files=[
        ("share/ament_index/resource_index/packages", ["resource/" + package_name]),
        ("share/" + package_name, ["package.xml"]),
        (os.path.join("share", package_name, "launch"), glob("launch/*.py")),
        (os.path.join("share", package_name, "params"), glob("params/*.yaml")),
    ],
    install_requires=["setuptools"],
    zip_safe=True,
    maintainer="maria",
    maintainer_email="mariapushkina2005@gmail.com",
    description="ROS 2 study package",
    license="TODO: License declaration",
    tests_require=["pytest"],
    entry_points={
        "console_scripts": [
            "time_printer = super_maria_study_pkg.scripts.time_printer:main",
            "even_pub = super_maria_study_pkg.scripts.even_number_publisher:main",
            "overflow_listener = super_maria_study_pkg.scripts.overflow_listener:main",
        ],
    },
)
