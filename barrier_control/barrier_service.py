#!/usr/bin/env python3

import rclpy
from rclpy.node import Node
from std_srvs.srv import SetBool  # we can define custom srv later if needed
import serial

class BarrierService(Node):
    def __init__(self):
        super().__init__('barrier_service')
        self.srv = self.create_service(SetBool, 'move_barrier', self.move_barrier_callback)

        # Configure serial (update port to match your Arduino, e.g. /dev/ttyUSB0)
        self.ser = serial.Serial('/dev/ttyUSB0', 9600, timeout=1)
        self.get_logger().info("Barrier service ready. Waiting for requests...")

    def move_barrier_callback(self, request, response):
        # Example: True=90°, False=180° (later we’ll expand for 0, 90, 180)
        if request.data:  
            command = "90\n"
        else:
            command = "180\n"

        try:
            self.ser.write(command.encode())
            self.get_logger().info(f"Sent command: {command.strip()}")
            response.success = True
            response.message = f"Barrier moved to {command.strip()} degrees"
        except Exception as e:
            self.get_logger().error(f"Error: {e}")
            response.success = False
            response.message = str(e)

        return response


def main(args=None):
    rclpy.init(args=args)
    node = BarrierService()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
