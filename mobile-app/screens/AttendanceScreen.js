import React, { useState, useRef } from 'react';
import { View, Text, Button, Image, Alert, ScrollView } from 'react-native';
import { Camera, CameraType } from 'expo-camera';
import api from '../utils/api';

export default function AttendanceScreen() {
  const [photo, setPhoto] = useState(null);
  const [result, setResult] = useState(null);
  const [showCamera, setShowCamera] = useState(false);
  const [permission, requestPermission] = Camera.useCameraPermissions();
  const cameraRef = useRef(null);

  if (!permission) return null;
  if (!permission.granted) {
    return (
      <View style={{ flex: 1, justifyContent: 'center', alignItems: 'center' }}>
        <Text>Camera permission is required</Text>
        <Button title="Grant Permission" onPress={requestPermission} />
      </View>
    );
  }

  const takePicture = async () => {
    if (cameraRef.current) {
      const pic = await cameraRef.current.takePictureAsync({ quality: 0.7 });
      setPhoto(pic.uri);
      setShowCamera(false);
    }
  };

  const recognize = async () => {
    if (!photo) {
      Alert.alert('Capture photo first');
      return;
    }
    try {
      const res = await api.recognize(photo);
      setResult(res);
      if (res.status === 'ok') {
        Alert.alert('Attendance recorded', `${res.student.name} (${res.student.id})`);
      } else {
        Alert.alert('Unknown face', JSON.stringify(res));
      }
    } catch (err) {
      Alert.alert('Error', err.message || 'Failed');
    }
  };

  if (showCamera) {
    return (
      <View style={{ flex: 1 }}>
        <Camera ref={cameraRef} style={{ flex: 1 }} type={CameraType.front} />
        <Button title="Capture Photo" onPress={takePicture} />
        <Button title="Cancel" onPress={() => setShowCamera(false)} />
      </View>
    );
  }

  return (
    <ScrollView contentContainerStyle={{ flexGrow: 1, padding: 20 }}>
      <Button title="Capture for Attendance" onPress={() => setShowCamera(true)} />
      {photo && <Image source={{ uri: photo }} style={{ width: 200, height: 200, marginTop: 10 }} />}
      <View style={{ height: 10 }} />
      <Button title="Mark Attendance" onPress={recognize} />
      {result && <Text style={{ marginTop: 10 }}>Result: {JSON.stringify(result)}</Text>}
    </ScrollView>
  );
}
