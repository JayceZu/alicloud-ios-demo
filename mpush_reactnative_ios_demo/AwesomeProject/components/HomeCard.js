/**
 * Homepage feature card for the Mobile Push demo.
 * @flow
 */

import React, { Component } from 'react';
import {
  StyleSheet,
  Text,
  View,
  TouchableOpacity,
} from 'react-native';

export default class HomeCard extends Component {
  render() {
    const { title, description, accentColor, onPress, testID } = this.props;

    return (
      <TouchableOpacity
        accessibilityLabel={title}
        activeOpacity={0.85}
        onPress={onPress}
        style={styles.card}
        testID={testID || 'home-card'}
      >
        <View style={[styles.accentBar, { backgroundColor: accentColor || '#FF6A00' }]} />
        <View style={styles.cardBody}>
          <Text style={styles.cardTitle}>{title}</Text>
          <Text style={styles.cardDescription}>{description}</Text>
        </View>
      </TouchableOpacity>
    );
  }
}

export const cardStyles = StyleSheet.create({
  card: {
    backgroundColor: '#FFFFFF',
    borderRadius: 12,
    marginHorizontal: 16,
    marginBottom: 14,
    overflow: 'hidden',
    borderWidth: StyleSheet.hairlineWidth,
    borderColor: 'rgba(15, 40, 70, 0.08)',
    // iOS shadow
    shadowColor: '#0F2846',
    shadowOffset: { width: 0, height: 6 },
    shadowOpacity: 0.12,
    shadowRadius: 12,
    // Android elevation (kept for cross-platform readiness)
    elevation: 4,
  },
  accentBar: {
    height: 4,
    width: '100%',
  },
  cardBody: {
    paddingHorizontal: 18,
    paddingVertical: 16,
  },
  cardTitle: {
    fontSize: 17,
    fontWeight: '600',
    color: '#102A43',
    marginBottom: 6,
    letterSpacing: 0.2,
  },
  cardDescription: {
    fontSize: 14,
    lineHeight: 20,
    color: '#486581',
  },
});

const styles = cardStyles;
