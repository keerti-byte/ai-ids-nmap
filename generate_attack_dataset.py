import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random

class AttackDatasetGenerator:
    def __init__(self, normal_samples=2000, attack_samples=2000):
        self.normal_samples = normal_samples
        self.attack_samples = attack_samples
        self.data = []
    
    def generate_normal_traffic(self):
        """Generate normal network traffic patterns"""
        for i in range(self.normal_samples):
            record = {
                'timestamp': (datetime.now() - timedelta(seconds=random.randint(0, 10000))).isoformat(),
                'src_ip': f"192.168.1.{random.randint(1, 254)}",
                'dst_ip': f"10.0.0.{random.randint(1, 254)}",
                'src_port': random.randint(1024, 65535),
                'dst_port': random.choice([22, 80, 443, 3306, 5432]),
                'protocol': random.choice(['TCP', 'UDP']),
                'packet_size': random.randint(50, 1500),
                'packet_count': random.randint(1, 10),
                'syn_count': random.randint(0, 2),
                'fin_count': random.randint(0, 1),
                'rst_count': random.randint(0, 1),
                'ack_count': random.randint(1, 5),
                'unique_ports': random.randint(1, 5),
                'time_duration': random.uniform(0.1, 5.0),
                'bytes_sent': random.randint(100, 10000),
                'bytes_received': random.randint(100, 10000),
                'label': 0  # 0 = Normal
            }
            self.data.append(record)
    
    def generate_syn_scan(self):
        """SYN Scan: Many SYN packets without completing handshake"""
        for i in range(int(self.attack_samples * 0.2)):
            record = {
                'timestamp': (datetime.now() - timedelta(seconds=random.randint(0, 10000))).isoformat(),
                'src_ip': f"192.168.1.{random.randint(1, 254)}",
                'dst_ip': f"10.0.0.{random.randint(1, 254)}",
                'src_port': random.randint(1024, 65535),
                'dst_port': random.choice([22, 80, 443, 8080, 3306]),
                'protocol': 'TCP',
                'packet_size': 60,  # SYN packets are small
                'packet_count': random.randint(50, 200),
                'syn_count': random.randint(50, 200),  # Many SYN flags
                'fin_count': 0,
                'rst_count': random.randint(0, 10),
                'ack_count': random.randint(0, 5),
                'unique_ports': random.randint(10, 50),  # Multiple ports
                'time_duration': random.uniform(1, 10),
                'bytes_sent': random.randint(1000, 5000),
                'bytes_received': random.randint(100, 500),
                'label': 1  # 1 = SYN Scan
            }
            self.data.append(record)
    
    def generate_fin_scan(self):
        """FIN Scan: FIN packets without ACK"""
        for i in range(int(self.attack_samples * 0.15)):
            record = {
                'timestamp': (datetime.now() - timedelta(seconds=random.randint(0, 10000))).isoformat(),
                'src_ip': f"192.168.1.{random.randint(1, 254)}",
                'dst_ip': f"10.0.0.{random.randint(1, 254)}",
                'src_port': random.randint(1024, 65535),
                'dst_port': random.choice([22, 80, 443, 8080]),
                'protocol': 'TCP',
                'packet_size': 60,
                'packet_count': random.randint(30, 100),
                'syn_count': 0,
                'fin_count': random.randint(30, 100),  # Many FIN flags
                'rst_count': random.randint(0, 50),
                'ack_count': 0,  # NO ACK = Suspicious
                'unique_ports': random.randint(5, 30),
                'time_duration': random.uniform(1, 10),
                'bytes_sent': random.randint(500, 3000),
                'bytes_received': random.randint(100, 500),
                'label': 2  # 2 = FIN Scan
            }
            self.data.append(record)
    
    def generate_udp_scan(self):
        """UDP Scan: High volume UDP to closed ports"""
        for i in range(int(self.attack_samples * 0.15)):
            record = {
                'timestamp': (datetime.now() - timedelta(seconds=random.randint(0, 10000))).isoformat(),
                'src_ip': f"192.168.1.{random.randint(1, 254)}",
                'dst_ip': f"10.0.0.{random.randint(1, 254)}",
                'src_port': random.randint(1024, 65535),
                'dst_port': random.randint(1, 65535),
                'protocol': 'UDP',
                'packet_size': random.randint(50, 200),
                'packet_count': random.randint(100, 500),  # High volume
                'syn_count': 0,
                'fin_count': 0,
                'rst_count': 0,
                'ack_count': 0,
                'unique_ports': random.randint(50, 200),  # Many different ports
                'time_duration': random.uniform(2, 15),
                'bytes_sent': random.randint(5000, 20000),
                'bytes_received': random.randint(100, 1000),
                'label': 3  # 3 = UDP Scan
            }
            self.data.append(record)
    
    def generate_port_scan(self):
        """Rapid port scanning on single target"""
        for i in range(int(self.attack_samples * 0.25)):
            record = {
                'timestamp': (datetime.now() - timedelta(seconds=random.randint(0, 10000))).isoformat(),
                'src_ip': f"192.168.1.{random.randint(1, 254)}",
                'dst_ip': f"10.0.0.1",  # Single target
                'src_port': random.randint(1024, 65535),
                'dst_port': random.randint(1, 65535),
                'protocol': random.choice(['TCP', 'UDP']),
                'packet_size': random.randint(50, 100),
                'packet_count': random.randint(200, 1000),  # Many packets
                'syn_count': random.randint(50, 300),
                'fin_count': random.randint(0, 50),
                'rst_count': random.randint(0, 100),
                'ack_count': random.randint(0, 50),
                'unique_ports': random.randint(100, 500),  # MANY ports
                'time_duration': random.uniform(1, 20),
                'bytes_sent': random.randint(10000, 50000),
                'bytes_received': random.randint(100, 5000),
                'label': 4  # 4 = Port Scan
            }
            self.data.append(record)
    
    def generate_version_probe(self):
        """Service version detection probes"""
        for i in range(int(self.attack_samples * 0.15)):
            record = {
                'timestamp': (datetime.now() - timedelta(seconds=random.randint(0, 10000))).isoformat(),
                'src_ip': f"192.168.1.{random.randint(1, 254)}",
                'dst_ip': f"10.0.0.{random.randint(1, 254)}",
                'src_port': random.randint(1024, 65535),
                'dst_port': random.choice([22, 80, 443, 3306, 5432, 8080]),
                'protocol': 'TCP',
                'packet_size': random.randint(100, 500),  # Larger packets
                'packet_count': random.randint(20, 100),
                'syn_count': random.randint(5, 20),
                'fin_count': 0,
                'rst_count': 0,
                'ack_count': random.randint(10, 30),
                'unique_ports': random.randint(3, 10),
                'time_duration': random.uniform(0.5, 5),
                'bytes_sent': random.randint(1000, 5000),
                'bytes_received': random.randint(500, 5000),
                'label': 5  # 5 = Version Probe
            }
            self.data.append(record)
    
    def generate_dataset(self):
        """Generate complete dataset"""
        print("Generating normal traffic...")
        self.generate_normal_traffic()
        
        print("Generating SYN scans...")
        self.generate_syn_scan()
        
        print("Generating FIN scans...")
        self.generate_fin_scan()
        
        print("Generating UDP scans...")
        self.generate_udp_scan()
        
        print("Generating port scans...")
        self.generate_port_scan()
        
        print("Generating version probes...")
        self.generate_version_probe()
        
        # Shuffle data
        random.shuffle(self.data)
        
        # Convert to DataFrame
        df = pd.DataFrame(self.data)
        return df
    
    def save_to_csv(self, filename='attack_dataset.csv'):
        """Save dataset to CSV"""
        df = self.generate_dataset()
        df.to_csv(filename, index=False)
        print(f"\n✅ Dataset saved to {filename}")
        print(f"   Total records: {len(df)}")
        print(f"   Attack types: {df['label'].nunique()}")
        print(f"   Distribution:\n{df['label'].value_counts().sort_index()}")
        return df

# Generate the dataset
if __name__ == "__main__":
    print("Generating Realistic Attack Dataset...")
    print("=" * 60)
    
    generator = AttackDatasetGenerator(normal_samples=2000, attack_samples=2000)
    df = generator.save_to_csv('attack_dataset.csv')
    
    print("\n" + "=" * 60)
    print("Dataset ready! Use with your IDS:")
    print("  python test_ids.py --dataset attack_dataset.csv")
