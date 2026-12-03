/*
 * test/test_wav_check/test_main.cpp  -  ESP32-RC-Sound
 *
 * Prueft wav_check.h (WAV-Kopf beim Hochladen, seit v7.28) auf dem
 * Entwicklungsrechner:   pio test -e native
 */

#include <unity.h>
#include <string.h>
#include "../../src/ESP32-RC-Sound/wav_check.h"

void setUp(void) {}
void tearDown(void) {}

static uint8_t buf[64];

static void mk(uint16_t fmt, uint16_t ch, uint32_t rate, uint16_t bits) {
    memset(buf, 0, sizeof(buf));
    memcpy(buf, "RIFF", 4); memcpy(buf + 8, "WAVE", 4); memcpy(buf + 12, "fmt ", 4);
    buf[16] = 16;
    buf[20] = fmt & 0xFF; buf[21] = fmt >> 8;
    buf[22] = ch;
    buf[24] = rate & 0xFF; buf[25] = (rate >> 8) & 0xFF; buf[26] = (rate >> 16) & 0xFF;
    buf[34] = bits;
    memcpy(buf + 36, "data", 4);
}

static void test_ok(void) {
    mk(1, 1, 22050, 16); TEST_ASSERT_NULL(wavCheckHeader(buf, sizeof(buf), 0));
    mk(1, 2, 48000, 8);  TEST_ASSERT_NULL(wavCheckHeader(buf, sizeof(buf), 1000));
}
static void test_limits(void) {
    mk(1, 1, 96000, 16); TEST_ASSERT_EQUAL_STRING("wav_rate", wavCheckHeader(buf, sizeof(buf), 0));
    mk(1, 1, 44100, 24); TEST_ASSERT_EQUAL_STRING("wav_bits", wavCheckHeader(buf, sizeof(buf), 0));
    mk(1, 6, 44100, 16); TEST_ASSERT_EQUAL_STRING("wav_channels", wavCheckHeader(buf, sizeof(buf), 0));
    mk(2, 1, 22050, 4);  TEST_ASSERT_EQUAL_STRING("wav_format", wavCheckHeader(buf, sizeof(buf), 0));
}
static void test_not_wav(void) {
    mk(1, 1, 22050, 16); memcpy(buf, "ID3", 3);
    TEST_ASSERT_EQUAL_STRING("wav_mp3", wavCheckHeader(buf, sizeof(buf), 0));
    mk(1, 1, 22050, 16); memcpy(buf, "OggS", 4);
    TEST_ASSERT_EQUAL_STRING("wav_riff", wavCheckHeader(buf, sizeof(buf), 0));
    mk(1, 1, 22050, 16); memcpy(buf + 8, "AVI ", 4);
    TEST_ASSERT_EQUAL_STRING("wav_wave", wavCheckHeader(buf, sizeof(buf), 0));
    mk(1, 1, 22050, 16);
    TEST_ASSERT_EQUAL_STRING("wav_short", wavCheckHeader(buf, 8, 0));
    TEST_ASSERT_EQUAL_STRING("wav_short", wavCheckHeader(buf, sizeof(buf), 30));
}

int main(int, char**) {
    UNITY_BEGIN();
    RUN_TEST(test_ok);
    RUN_TEST(test_limits);
    RUN_TEST(test_not_wav);
    return UNITY_END();
}
