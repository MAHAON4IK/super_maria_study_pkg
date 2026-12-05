#!/usr/bin/env python3
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, OpaqueFunction
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node

def launch_setup(context, *args, **kwargs):
    mode = LaunchConfiguration("mode").perform(context)
    pub_name = LaunchConfiguration("pub_name").perform(context)
    listener_name = LaunchConfiguration("listener_name").perform(context)
    custom_even_topic = LaunchConfiguration("even_topic").perform(context)
    overflow_topic = LaunchConfiguration("overflow_topic").perform(context)

    if mode == "fast":
        frequency = 20.0
        threshold = 50
        even_topic = "/even_numbers_fast"
    elif mode == "slow":
        frequency = 5.0
        threshold = 150
        even_topic = "/even_numbers_slow"
    else:
        frequency = 8.0
        threshold = 80
        even_topic = "/even_numbers"

    if custom_even_topic:
        even_topic = custom_even_topic

    publisher_node = Node(
        package="super_maria_study_pkg",
        executable="even_pub",
        name=pub_name,
        output="screen",
        parameters=[
            {"publish_frequency": frequency},
            {"overflow_threshold": threshold},
            {"even_topic": even_topic},
            {"overflow_topic": overflow_topic},
        ],
    )

    listener_node = Node(
        package="super_maria_study_pkg",
        executable="overflow_listener",
        name=listener_name,
        output="screen",
        parameters=[
            {"overflow_topic": overflow_topic},
        ],
    )

    return [publisher_node, listener_node]

def generate_launch_description():
    return LaunchDescription([
        DeclareLaunchArgument("mode", default_value="default", description="Режим: default (8 Гц), fast (20 Гц), slow (5 Гц)"),
        DeclareLaunchArgument("pub_name", default_value="even_pub", description="Имя узла публикатора"),
        DeclareLaunchArgument("listener_name", default_value="overflow_listener", description="Имя узла слушателя"),
        DeclareLaunchArgument("even_topic", default_value="", description="Переопределение имени основного топика"),
        DeclareLaunchArgument("overflow_topic", default_value="/overflow", description="Имя топика переполнения"),
        OpaqueFunction(function=launch_setup),
    ])
