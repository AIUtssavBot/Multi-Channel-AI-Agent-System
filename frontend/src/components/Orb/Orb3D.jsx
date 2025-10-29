// ============================================================================
// src/components/Orb/Orb3D.jsx - 3D Animated Orb
// ============================================================================

import React, { useRef, useMemo } from 'react';
import { Canvas, useFrame } from '@react-three/fiber';
import { Sphere, MeshDistortMaterial } from '@react-three/drei';
import * as THREE from 'three';

const AnimatedOrb = ({ agent, isListening }) => {
  const meshRef = useRef();
  const materialRef = useRef();

  const agentColors = {
    research: '#3B82F6',
    code: '#10B981',
    analysis: '#F59E0B',
    creative: '#8B5CF6',
    assistant: '#EC4899',
    default: '#6B7280'
  };

  const currentColor = agentColors[agent] || agentColors.default;

  useFrame((state) => {
    if (meshRef.current) {
      meshRef.current.rotation.x = Math.sin(state.clock.elapsedTime * 0.2) * 0.1;
      meshRef.current.rotation.y += 0.005;
      
      if (isListening) {
        meshRef.current.scale.setScalar(1 + Math.sin(state.clock.elapsedTime * 3) * 0.1);
      }
    }
    
    if (materialRef.current) {
      const pulse = Math.sin(state.clock.elapsedTime * 2) * 0.2 + 0.8;
      materialRef.current.emissiveIntensity = pulse;
    }
  });

  return (
    <>
      <Sphere ref={meshRef} args={[1.8, 128, 128]}>
        <MeshDistortMaterial
          ref={materialRef}
          color={currentColor}
          emissive={currentColor}
          emissiveIntensity={0.6}
          distort={0.2}
          speed={1.5}
          roughness={0.1}
          metalness={0.9}
        />
      </Sphere>
      
      {/* Refined outer glow */}
      <Sphere args={[2.2, 64, 64]}>
        <meshBasicMaterial
          color={currentColor}
          transparent
          opacity={0.08}
          side={THREE.BackSide}
        />
      </Sphere>
    </>
  );
};

const Orb3D = ({ agent, isListening }) => {
  return (
    <Canvas camera={{ position: [0, 0, 8], fov: 50 }}>
      <ambientLight intensity={0.3} />
      <pointLight position={[10, 10, 10]} intensity={1} />
      <pointLight position={[-10, -10, -10]} intensity={0.5} color="#8B5CF6" />
      <AnimatedOrb agent={agent} isListening={isListening} />
    </Canvas>
  );
};

export default Orb3D;