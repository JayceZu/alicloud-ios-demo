/**
 * Alicloud Mobile Push — React Native iOS Demo
 * Homepage with feature cards.
 * @flow
 */

import React, { Component } from 'react';
import {
  AppRegistry,
  StyleSheet,
  Text,
  View,
  ScrollView,
  Alert,
  NativeAppEventEmitter,
  StatusBar,
} from 'react-native';
import HomeCard from './components/HomeCard';

const FEATURE_CARDS = [
  {
    id: 'push-message',
    title: '消息推送',
    description: '接收并展示阿里云移动推送下发的通知与透传消息。',
    accentColor: '#FF6A00',
  },
  {
    id: 'device-id',
    title: '设备标识',
    description: '查看当前设备 DeviceId，用于定向推送与调试排查。',
    accentColor: '#1473E6',
  },
  {
    id: 'channel',
    title: '通道状态',
    description: '确认推送通道连接情况，保障消息可达性。',
    accentColor: '#0D9488',
  },
  {
    id: 'debug',
    title: '联调说明',
    description: '编辑 index.ios.js 后 Cmd+R 热重载；Cmd+D 打开开发菜单。',
    accentColor: '#B45309',
  },
];

export default class AwesomeProject extends Component {
  handleCardPress(card) {
    Alert.alert(card.title, card.description);
  }

  render() {
    return (
      <View style={styles.screen}>
        <StatusBar barStyle="light-content" />
        <View style={styles.hero}>
          <Text style={styles.brand}>阿里云移动推送</Text>
          <Text style={styles.heroTitle}>Push iOS Demo</Text>
          <Text style={styles.heroSubtitle}>
            基于 React Native 的移动推送能力演示首页
          </Text>
        </View>

        <ScrollView
          contentContainerStyle={styles.cardList}
          style={styles.scroll}
          testID="home-scroll"
        >
          <Text style={styles.sectionLabel}>功能卡片</Text>
          {FEATURE_CARDS.map((card) => (
            <HomeCard
              key={card.id}
              title={card.title}
              description={card.description}
              accentColor={card.accentColor}
              testID={`home-card-${card.id}`}
              onPress={() => this.handleCardPress(card)}
            />
          ))}
        </ScrollView>
      </View>
    );
  }

  componentDidMount() {
    this.subscription1 = NativeAppEventEmitter.addListener(
      'MessageReminder',
      (reminder) => {
        console.log('here1');
        alert(reminder.title + '\n' + reminder.body);
      }
    );

    this.subscription2 = NativeAppEventEmitter.addListener(
      'DeviceIdReminder',
      (reminder) => {
        console.log('here2');
        alert('deviceId: ' + reminder.deviceId);
      }
    );
  }

  componentWillUnmount() {
    if (this.subscription1) {
      this.subscription1.remove();
    }
    if (this.subscription2) {
      this.subscription2.remove();
    }
  }
}

const styles = StyleSheet.create({
  screen: {
    flex: 1,
    backgroundColor: '#E8EEF5',
  },
  hero: {
    backgroundColor: '#0F2846',
    paddingTop: 54,
    paddingBottom: 28,
    paddingHorizontal: 20,
    borderBottomLeftRadius: 24,
    borderBottomRightRadius: 24,
  },
  brand: {
    fontSize: 28,
    fontWeight: '700',
    color: '#FFFFFF',
    letterSpacing: 0.5,
    marginBottom: 8,
  },
  heroTitle: {
    fontSize: 18,
    fontWeight: '500',
    color: '#FF6A00',
    marginBottom: 8,
  },
  heroSubtitle: {
    fontSize: 14,
    lineHeight: 20,
    color: 'rgba(255, 255, 255, 0.78)',
    maxWidth: 320,
  },
  scroll: {
    flex: 1,
  },
  cardList: {
    paddingTop: 20,
    paddingBottom: 32,
  },
  sectionLabel: {
    marginHorizontal: 20,
    marginBottom: 12,
    fontSize: 13,
    fontWeight: '600',
    color: '#627D98',
    letterSpacing: 0.8,
  },
});

AppRegistry.registerComponent('AwesomeProject', () => AwesomeProject);
