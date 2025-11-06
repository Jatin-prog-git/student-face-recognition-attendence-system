import React, { useState, useRef } from 'react';
import { View, Text, TextInput, Button, Image, Alert, ScrollView } from 'react-native';
import { Camera, CameraType } from 'expo-camera';
import api from '../utils/api';

export default function RegisterScreen({ navigation }) {
  const [name, setName] = useState('');
  const [clazz, setClazz] = useState('');
  const [photo, setPhoto] = useState(null);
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

  const submit = async () => {
    if (!name || !clazz || !photo) {
      Alert.alert('Fill name, class and capture photo');
      return;
    }
    try {
      const res = await api.registerStudent(name, clazz, photo);
      if (res.status === 'ok') {
        Alert.alert('Registered', `ID: ${res.student_id}`);
        setName('');
        setClazz('');
        setPhoto(null);
      } else {
        Alert.alert('Error', JSON.stringify(res));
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
      <Text>Name</Text>
      <TextInput
        value={name}
        onChangeText={setName}
        style={{ borderWidth: 1, padding: 8, marginBottom: 10 }}
      />
      <Text>Class</Text>
      <TextInput
        value={clazz}
        onChangeText={setClazz}
        style={{ borderWidth: 1, padding: 8, marginBottom: 10 }}
      />
      <Button title="Capture Photo" onPress={() => setShowCamera(true)} />
      {photo && <Image source={{ uri: photo }} style={{ width: 200, height: 200, marginTop: 10 }} />}
      <View style={{ height: 10 }} />
      <Button title="Register Student" onPress={submit} />
      <View style={{ height: 20 }} />
      <Button title="Go to Attendance" onPress={() => navigation.navigate('Attendance')} />
    </ScrollView>
  );
}
